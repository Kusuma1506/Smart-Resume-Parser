# app.py
import streamlit as st
from parser import extract_text
from nlp import parse_resume_text
from utils import save_json
import pandas as pd
from pathlib import Path
import json


st.set_page_config(page_title='Smart Resume Parser')
st.title('Smart Resume Parser')


uploaded = st.file_uploader('Upload a resume (PDF or DOCX)', type=['pdf','docx','doc'])
if uploaded is not None:
    tpath = Path('tmp') / uploaded.name
tpath.parent.mkdir(parents=True, exist_ok=True)
with open(tpath, 'wb') as f:
    f.write(uploaded.getbuffer())
st.info(f'Saved to {tpath}')


text = extract_text(str(tpath))
st.subheader('Extracted text (first 800 chars)')
st.code(text[:800])


parsed = parse_resume_text(text)
st.subheader('Parsed JSON')
st.json(parsed)


# Downloads
outdir = Path('outputs')
outdir.mkdir(parents=True, exist_ok=True)
json_path = outdir / (uploaded.name + '.json')
save_json(parsed, str(json_path))


st.markdown(f'Download parsed JSON: **{json_path}**')


if parsed.get('skills'):
    st.subheader('Skills (table)')
df = pd.DataFrame({'skill': parsed['skills']})
st.dataframe(df)
csv_path = outdir / (uploaded.name + '.skills.csv')
df.to_csv(csv_path, index=False)
st.markdown(f'Download skills CSV: **{csv_path}**')