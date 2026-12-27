import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "synthetic"


def generate_data():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    cities = ["Karachi", "Lahore", "Islamabad", "Sukkur", "Hyderabad"]
    skills = [
        "Python", "python", "Java", "JavaScript",
        "Node.js", "NodeJS", "SQL", "Machine Learning",
        "HTML", "CSS", "React"
    ]

    candidates = []
    for i in range(1, 301):
        raw_skills = random.sample(skills, k=random.randint(1, 5))
        candidates.append({
            "candidate_id": f"C{i:03}",
            "city": random.choice(cities),
            "years_exp": random.randint(0, 8),
            "raw_skills": raw_skills,
            "resume_text": f"Candidate with skills: {', '.join(raw_skills)}"
        })

    jobs = []
    titles = ["Python Developer", "Data Analyst", "ML Engineer",
              "Web Developer", "Software Engineer"]

    for i in range(1, 61):
        required = random.sample(skills, k=3)
        preferred = random.sample(skills, k=2)
        jobs.append({
            "job_id": f"J{i:03}",
            "title": random.choice(titles),
            "required_skills": required,
            "preferred_skills": preferred,
            "created_at": (
                datetime(2026, 1, 1) +
                timedelta(days=random.randint(0, 180))
            ).isoformat()
        })

    applications = []
    for i in range(1200):
        applications.append({
            "candidate_id": random.choice(candidates)["candidate_id"],
            "job_id": random.choice(jobs)["job_id"],
            "applied_at": (
                datetime(2026, 1, 1) +
                timedelta(days=random.randint(0, 180))
            ).isoformat(),
            "shortlisted": random.randint(0, 1)
        })

    for filename, records in [
        ("candidates.jsonl", candidates),
        ("jobs.jsonl", jobs),
        ("applications.jsonl", applications)
    ]:
        with open(DATA_DIR / filename, "w", encoding="utf-8") as file:
            for record in records:
                file.write(json.dumps(record) + "\n")

    print("Dataset generated successfully!")
    print("Candidates:", len(candidates))
    print("Jobs:", len(jobs))
    print("Applications:", len(applications))


if __name__ == "__main__":
    generate_data()