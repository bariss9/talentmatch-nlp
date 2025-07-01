import re
import unicodedata

def clean_text(text):
    
    text = unicodedata.normalize("NFKC", text)

    text = re.sub(r'\s+', ' ', text)

    text = re.sub(r'[•●■□◆►▪]', '-', text)

    text = re.sub(r'[^\x00-\x7FğüşıöçĞÜŞİÖÇa-zA-Z0-9 ,.:;!?%\-–()\[\]\n]', '', text)

    text = re.sub(r' *\n *', '\n', text)

    return text.strip()
  