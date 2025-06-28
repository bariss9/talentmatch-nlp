import unicodedata

#normalize text
def clean_text(text):
    text = unicodedata.normalize("NFKD",text)
    text = text.replace('\uFFFD', '')

    return text


