import fitz # PyMuPDF
from docx import Document
from pathlib import Path




def extract_text_from_pdf(path: str) -> str:
    doc = fitz.open(path)
    text_parts = []
    for page in doc:
        text_parts.append(page.get_text()
                          if hasattr(page, 'get_text') else page.getText())
        return "\n".join(text_parts)




def extract_text_from_docx(path: str) -> str:
    doc = Document(path)
    paragraphs = [p.text for p in doc.paragraphs if p.text and not p.text.isspace()]
    return "\n".join(paragraphs)




def extract_text(path: str) -> str:
    p = Path(path)
    if p.suffix.lower() == '.pdf':
        return extract_text_from_pdf(str(p))
    elif p.suffix.lower() in ('.docx', '.doc'):
        return extract_text_from_docx(str(p))
    else:
        raise ValueError('Unsupported file type: ' + p.suffix)