from sentence_transformers import SentenceTransformer, util

# SBERT model
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

def embed_text(text):

    return model.encode(text, convert_to_tensor=True)

def extract_skills_from_string(skill_text):
  
    lines = skill_text.lower().splitlines()
    skills = set()

    for line in lines:
        for part in line.split(","):
            cleaned = part.strip()
            if cleaned:
                skills.add(cleaned)
    return skills

def match(cv_info, job_info):
   
    #semantic similarity
    cv_text = (cv_info.get("experience", "") or "") + " " + (cv_info.get("skills", "") or "")
    job_text = (job_info.get("job_description", "") or "") + " " + (job_info.get("skill", "") or "")

    cv_embedding = embed_text(cv_text)
    job_embedding = embed_text(job_text)
    similarity = util.cos_sim(cv_embedding, job_embedding).item()

    #missing skills
    cv_skills = extract_skills_from_string(cv_info.get("skills", ""))
    job_skills = extract_skills_from_string(job_info.get("skill", ""))
    missing_skills = sorted(list(job_skills - cv_skills))

    return {
        "similarity_score": round(similarity * 100, 2),
        "missing_skills": missing_skills
    }

