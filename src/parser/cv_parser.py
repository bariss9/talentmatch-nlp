import pdfplumber

# Function that allows cv to text
def read_pdf (file_path):
    full_text = ""  
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:  # if text is not None and text != "":
                full_text += text + "\n"
    return full_text


text = read_pdf("/Users/baris/Downloads/barisserinel_cv.pdf")
print(text)