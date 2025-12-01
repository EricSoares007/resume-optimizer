#!/usr/bin/env python3

import argparse
import json
import re
import os

COMMON_SKILLS = [
    "python", "sql", "tableau", "power bi", "excel", "data analysis",
    "machine learning", "nlp", "java", "html", "css", "javascript",
    "api", "aws", "linux", "kali", "cybersecurity", "statistics",
    "ga4", "looker studio", "seo", "bash", "docker", "etl"
]

def load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-z0-9+ .]', '', text)
    return text

def extract_keywords(text: str):
    found = []
    for skill in COMMON_SKILLS:
        if skill in text:
            found.append(skill)
    return list(set(found))

def compute_score(resume_keywords, job_keywords):
    if not job_keywords:
        return 0
    
    matched = set(resume_keywords).intersection(set(job_keywords))
    score = (len(matched) / len(job_keywords)) * 100
    
    return round(score, 2), matched

def get_missing_skills(resume_keywords, job_keywords):
    missing = set(job_keywords) - set(resume_keywords)
    return list(missing)

def main():
    parser = argparse.ArgumentParser(description="Resume Keyword Optimization Tool")
    parser.add_argument("--resume", required=True, help="Path to resume text file")
    parser.add_argument("--job", required=True, help="Path to job description text file")

    args = parser.parse_args()

    resume_raw = clean_text(load_text(args.resume))
    job_raw = clean_text(load_text(args.job))

    resume_keywords = extract_keywords(resume_raw)
    job_keywords = extract_keywords(job_raw)

    score, matched = compute_score(resume_keywords, job_keywords)
    missing = get_missing_skills(resume_keywords, job_keywords)

    result = {
        "resume_keywords": resume_keywords,
        "job_keywords": job_keywords,
        "matched_keywords": list(matched),
        "missing_keywords": missing,
        "score": score
    }

    os.makedirs("output", exist_ok=True)

    with open("output/report.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    print(f"[✔] Score: {score}%")
    print(f"[✔] Missing skills: {', '.join(missing) if missing else 'None'}")
    print("[✔] Full report saved to output/report.json")

if __name__ == "__main__":
    main()
