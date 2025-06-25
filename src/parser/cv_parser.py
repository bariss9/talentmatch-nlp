import pdfplumber
from docx import Document
import re # regex
import stanza #nlp library
import unicodedata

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

nlp = stanza.Pipeline("tr") #tr nlp model

def extract_fields(text): # this text come from red_pdf() or read_docx()
    result = {} # every info which extract is in this variable

    #e-mail extract

    email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    email_match = re.search(email_pattern, text)
    if email_match is not None:
        result["email"] = email_match.group()
    else:
        result["email"] = None 


    #phone number extract

    phone_pattern = r"(\+90\s?\d{3}\s?\d{3}\s?\d{2}\s?\d{2})|(\d{3}[\s\-]?\d{3}[\s\-]?\d{4})"
    phone_match = re.search(phone_pattern, text)
    if phone_match is not None:
        result["phone"] = phone_match.group()
    else:
        result["phone"] = None             


    #name extract
    
    doc = nlp(text) # read() fonksiyonlarından gelen texti işliyoruz anlamlı kelimeleri almak için
    found_name = None
    for ent in doc.ents: #ent -> anlamlı kelimeler 
                         #doc.ents->anlamlı kelime listesi işlenmiş listedeki
        if ent.type == "PERSON ":
            found_name = ent.text
            break
    if found_name is not None:
        result["name"] = found_name
    else:
        result["name"] = None       

    return result


#education, experience and skills extract

EDUCATION_KEYWORDS = ["eğitim", "öğrenim", "akademik geçmiş"]
EXPERIENCE_KEYWORDS = ["iş deneyimi", "çalışma geçmişi", "deneyim", "tecrübeler"]
SKILL_KEYWORDS = ["beceriler", "yetenekler", "yazılım bilgisi", "skills"]
    
def extract_sections(text):
    lines = text.lower().splitlines() 

    sections = {
        "education": "",
        "experience": "",
        "skills": ""
    }

    current_sections = None 

    for line in lines:
        line = line.strip()
        #yani aslında burda continue önce bizim keywordlerimizi yani başlıklarımızı buluyor
        #sonrasında başlığı almak yerine 2. döngüye geçiyor ve hali hazırda bulunduğumuz başlık için gerekli olacak satırı alır 
        #yani başlıktan sonra gelen satır -> eğitim başlık olsun bunu çıktıya eklemez fakar educationda oluruz
        #eğitimden sonraki satırda çukurova üniversitesi bilgisayar mühendisliği olan yeri current sectiona alıp döngüyü devam ettiriyor.
        if any(keyword in line for keyword in EDUCATION_KEYWORDS):
            current_sections = "education"
            continue # eğer bu if çalışırsa diğer kontrolleri atlar ve diğer satıra geçer (continue)
        elif any(keyword in line for keyword in EXPERIENCE_KEYWORDS):
            current_sections = "experience"
            continue
        elif any(keyword in line for keyword in SKILL_KEYWORDS):
            current_sections = "skills"
            continue
        if current_sections is not None:
            sections[current_sections] += line + "\n"

    return sections                


# clean text

def clean_text(text):
    text = unicodedata.normalize("NFKD",text)
    text = text.replace('\uFFFD', '')

    return text


#end of parsing

def parse_cv(file_path):

    if file_path.endswith(".pdf"):
        text = read_pdf(file_path)
    elif file_path.endswith(".docx"):
        text = read_docx(file_path)
    else:
        raise ValueError("Desteklenmeyen dosya türü.")

    text = clean_text(text)

    #name, email, phone
    basic_info = extract_fields(text)

    #education, experience, skills
    sections = extract_sections(text)

    parsed = {
        "name": basic_info.get("name"),
        "email": basic_info.get("email"),
        "phone": basic_info.get("phone"),
        "education": sections.get("education"),
        "experience": sections.get("experience"),
        "skills": sections.get("skills"),
    }           

    return parsed


print(parse_cv("/Users/baris/Downloads/CV_Ornegi_Baris_Serinel.docx"))


    