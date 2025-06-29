from utils.text_cleaning import clean_text

def extract_job_info(text):
    #normalize text
    text = clean_text(text)
    lines = text.lower().splitlines()

    job_info = {
        "job_description":  "",
        "skill":  "",
        "job_title": ""
    }

    DESCRIPTION_KEYWORDS =["görev", "iş tanımı","görev tanımı"]
    SKILL_KEYWORDS = ["yetenekler", "yetkinlikler", "özellikler", "aranan özellikler",
                      "istenilen özellikler"]
    TITLE_KEYWORDS = ["pozisyon", "mevki"]

    current_section = None

    for line in lines:
        line = line.strip()
        if any( keyword in line for keyword in DESCRIPTION_KEYWORDS):
            current_section = "job_description"
            # this is the control mechanism that if content and head is in the same line
            content = line.split(":",1)[-1].strip()
            if content:
                job_info[current_section] += content + "\n"
            continue
        elif any(keyword in line for keyword in SKILL_KEYWORDS):
            current_section = "skill"
            content = line.split(":", 1)[-1].strip()
            if content:
                job_info[current_section] += content + "\n"
            continue    
        elif any(keyword in line for keyword in TITLE_KEYWORDS):
            current_section = "job_title"
            content = line.split(":", 1)[-1].strip()
            if content:
                job_info[current_section] += content + "\n"
            continue
        #if header and content is not in the same line this row is runs
        if current_section is not None:
            job_info[current_section] += line + "\n"                        

    return job_info

