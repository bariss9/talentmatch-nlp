import pdfplumber
from docx import Document

# Function that allows cv to text
def read_pdf (file_path):
    full_text = ""  
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:  # if text is not None and text != "":
                full_text += text + "\n"
    return full_text

def read_docx(file_path):
    document = Document(file_path)
    full_text = ""
    for para in document.paragraphs: #dosyadaki her paragrafın metinlerini full_text'e ekler
        full_text += para.text + "\n" #paragraflar word dosyasındaki her bir entera basmayla oluşan yeni başlangıçtan itibaren alınır
    return full_text        

    
