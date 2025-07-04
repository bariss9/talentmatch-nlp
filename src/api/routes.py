from fastapi import FastAPI, UploadFile, Form, File
from parser.cv_parser import parse_cv
from parser.job_parser import extract_job_info
from matching.semantic_matcher import match
import os
#client
app = FastAPI()

@app.post("/match/")
async def match_candidate(cv_file: UploadFile = File(...), job_text: str = Form(...)):
    os.makedirs("temp", exist_ok=True)
    
    filename = cv_file.filename
    ext = filename.split(".")[-1].lower()
    if ext not in ["pdf", "docx"]:
        return {"error": "Desteklenmeyen dosya türü. Lütfen pdf veya docx yükleyin."}
    
    file_path = f"temp/{filename}"
    with open(file_path, "wb") as f:
        f.write(await cv_file.read())
    
    try:
        cv_info = parse_cv(file_path)
    except ValueError as e:
        return {"error": str(e)}
    
    job_info = extract_job_info(job_text)
    result = match(cv_info, job_info)
    
    return result