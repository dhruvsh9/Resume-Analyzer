import re
import spacy 
from PyPDF2 import PdfReader
import docx


# Loading pretained NLP model #
nlp = spacy.load("en_core_web_sm")

#Function to extract text from pdf#
#EXTRACT ALL PAGES OF RESUME IN ONE STRING#
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

#FUNCTION TO EXTRACT TEXT FROM DOC FILE#
def extract_text_from_docx(file):
    doc = docx.Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

#PREPROECESS THE FILE(REMOVING ALL UNECCESSARY LINES,SYMBOLS)#
def preprocess(text):
    doc= nlp(text.lower())
    return (token.lemma_ for token in doc if token.is_alpha and not token.is_stop)

#MATCHING SKILLS#
def match_skills(tokens, skills):
    matched = []
    text = " ".join(tokens)   # convert list → string
    
    for skill in skills:
        if skill.lower() in text:
            matched.append(skill)
    
    return matched

# CALCULATING SCORE FOR MATCHED AND REQUIRED SKILLS#
def calculate_score(matched,required):
    if len(required) == 0:
        return 0
    return round(len(matched)/len(required)*100,2)


