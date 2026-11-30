import os
from pypdf import PdfReader
from docx import Document

def extract_attachment_text(file_path):
    if not os.path.exists(file_path):
        return "File nahi mili"
    
    ext = os.path.splitext(file_path)[1].lower()
    text = ""
    
    try:
        if ext == '.pdf':
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() or ""
        elif ext in ['.docx', '.doc']:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
    except Exception as e:
        print(f"Error reading attachment: {e}")
        
    return text.strip()
from src.processing.attachment_reader import extract_attachment_text