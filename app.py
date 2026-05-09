import streamlit as st
import json
from util import *

#PAGE HEADING #
st.set_page_config(page_title="RESUME ANALYZER",layout="centered")

#PAGE TITLE#
st.title("Ai resume analyzer")


#UPLOAD JOB ROLES#
with open("skills.json") as f:
    job_roles = json.load(f)


#UPLOAD RESUME BUTTON#
uploaded_file = st.file_uploader("Upload Resume",type=["pdf","docx"])

#SELECT ROLE FOR THE JOB#
role = st.selectbox("Select Job role",["None"] + list(job_roles.keys()))

#ADD CUSTOM SKIILS#
custom_input =st.text_input("Add custom skills(Seprated by comma)")

#PROCESS BUTTON TO ANALYZE RESUME #

if st.button("Analyze Resume "):
    
    if not uploaded_file:
        st.warning("Please Upload File")
        st.stop()
    
    if uploaded_file.name.endswith(".pdf"):
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = extract_text_from_docx(uploaded_file)
        
    tokens = preprocess(resume_text)

    required_skills = []
    
    if role!= "None":
        required_skills.extend(job_roles[role])
    if custom_input:
        custom_skills = [s.strip().lower() for s in custom_input.split(",")]
        required_skills.extend(custom_skills)
    
    required_skills = list(set(required_skills))
    
    matched = match_skills(tokens,required_skills)
    missing = list(set(required_skills)-set(matched))
    score = calculate_score(matched,required_skills)
    
    st.subheader("Results")
    st.write("Required Skill : ",required_skills)
    st.write("Matched skils :",matched)
    st.write("Missing :",missing)
    
    st.metric("Overall Score :",f"{score}%")
    
    
    