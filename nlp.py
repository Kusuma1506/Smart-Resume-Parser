import re
import spacy
from dateutil import parser as dateparser
from typing import List, Dict, Any


nlp = spacy.load('en_core_web_sm')


# Simple skill list - extend with a curated list or load from CSV
COMMON_SKILLS = [
'python', 'java', 'c++', 'c#', 'javascript', 'sql', 'tensorflow', 'pytorch',
'nlp', 'spaCy', 'pandas', 'numpy', 'scikit-learn', 'docker', 'aws', 'azure',
]


SKILL_PATTERN = re.compile(r"\\b(" + "|".join(re.escape(s) for s in COMMON_SKILLS) + r")\\b", re.I)


# Header-based section splitter
SECTION_HEADERS = [
'experience', 'work experience', 'professional experience', 'employment history',
'education', 'skills', 'projects', 'certifications', 'publications', 'summary', 'objective'
]
def split_sections(text: str) -> Dict[str, str]:
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    sections = {}
    current = 'raw'
    sections[current] = []
    for line in lines:
        low = line.lower().rstrip(':')
        if any(h == low or low.startswith(h + ' ') for h in SECTION_HEADERS):
            current = low
            sections[current] = []
        else:
            sections.setdefault(current, []).append(line)
    return {k: '\n'.join(v) for k, v in sections.items()}
def extract_contact(text: str) -> Dict[str, str]:
    m = re.search(r'[\w\.-]+@[\w\.-]+', text)
    if m:
        contact['email'] = m.group(0)
# phone
    m = re.search(r'(?:\+?\d{1,3}[\s-]?)?(?:\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{4})', text)
    if m:
        contact['phone'] = m.group(0)
# name: fallback to first LINE of resume or use NER
    doc = nlp(text[:200])
    for ent in doc.ents:
        if ent.label_ == 'PERSON':
            contact.setdefault('name', ent.text)
            break
    if 'name' not in contact:
        first_line = text.strip().splitlines()[0]
        contact['name'] = first_line
    return contact




def extract_skills(text: str) -> List[str]:
    found = set(m.group(0).lower() for m in SKILL_PATTERN.finditer(text))
    return sorted(found)




def extract_education(text: str) -> List[Dict[str, str]]:
    edu = []
    degree_regex = re.compile(r'(?P<degree>B\.?A\.?|BSc|B\.Sc|M\.?Sc|MSc|MBA|BTech|BS|MS|Ph\.?D\.?|Doctorate|Bachelor|Master|Associate)', re.I)
    year_regex = re.compile(r'\b(19|20)\d{2}\b')
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if degree_regex.search(line):
            years = year_regex.findall(line)
            edu.append({'line': line.strip(), 'years': years})
    return edu




def extract_experience_sections(text: str) -> List[Dict[str, Any]]:
    exps = []
    duration_regex = re.compile(r'([A-Za-z]{3,9}\s+\d{4}|\d{4})(?:\s*[\-|–to]+\s*)(Present|present|\d{4}|[A-Za-z]{3,9}\s+\d{4})')
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if duration_regex.search(line):
            block = ' '.join(lines[i:i+5])
            exps.append({'raw': block})
    return exps




def parse_resume_text(text: str) -> Dict[str, Any]:
    sections = split_sections(text)
    contact = extract_contact(text)
    skills = extract_skills(text)
    education = extract_education(text)
    experience = []
# prefer sectioned experience
    for key in sections:
        if 'experience' in key:
            experience = extract_experience_sections(sections[key])
            break
    if not experience:
        experience = extract_experience_sections(text)
        return {
            'contact': contact,
            'skills': skills,
            'education': education,
            'experience': experience,
           

            'sections': sections,
}