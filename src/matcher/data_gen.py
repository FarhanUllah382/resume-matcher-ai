"""Seeded synthetic data: the same seed always gives the same files."""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

CITIES = ["Lahore", "Karachi", "Islamabad", "Peshawar", "Swabi"]
# Each skill has messy variants on purpose (Week 2 will clean them)
SKILLS = [
    ["Python", "python ", "PYTHON"], ["Node.js", "NodeJS"], ["SQL", "sql"],
    ["FastAPI", "fast api"], ["scikit-learn", "sklearn"], ["Docker", "docker"],
    ["React", "ReactJS"], ["Git", "git "],
]
TITLES = ["ML Intern", "Data Analyst", "Backend Developer", "AI Engineer"]
START = datetime(2026, 1, 1)  # fixed date: never use datetime.now()


def pick_skills(rng, low, high):
    return [rng.choice(v) for v in rng.sample(SKILLS, rng.randint(low, high))]


def random_time(rng, first, last_day=180):
    return first + timedelta(seconds=rng.randrange((START + timedelta(days=last_day) - first).total_seconds().__int__()))


def generate(out_dir="data/synthetic", seed=42):
    rng = random.Random(seed)
    candidates = []
    for i in range(1, 301):
        fresh = rng.random() < 0.3
        skills = pick_skills(rng, 0, 2) if fresh else pick_skills(rng, 2, 6)
        years = 0 if fresh else rng.randint(1, 8)
        candidates.append({
            "candidate_id": f"C{i:04d}", "city": rng.choice(CITIES),
            "years_exp": years, "raw_skills": skills,
            "resume_text": f"{years} years experience. Skills: {', '.join(skills) or 'none listed'}.",
        })
    jobs = []
    for i in range(1, 61):
        chosen = pick_skills(rng, 4, 6)
        jobs.append({
            "job_id": f"J{i:03d}", "title": rng.choice(TITLES),
            "required_skills": chosen[:3], "preferred_skills": chosen[3:],
            "created_at": random_time(rng, START, 150).isoformat(),
        })
    outcomes, seen = [], set()
    while len(outcomes) < 1200:
        c, j = rng.choice(candidates), rng.choice(jobs)
        key = (c["candidate_id"], j["job_id"])
        if key in seen:
            continue
        seen.add(key)
        have = {s.strip().lower() for s in c["raw_skills"]}
        need = {s.strip().lower() for s in j["required_skills"]}
        chance = 0.05 + 0.7 * len(have & need) / len(need)  # better match, better odds
        outcomes.append({
            "candidate_id": key[0], "job_id": key[1],
            "applied_at": random_time(rng, datetime.fromisoformat(j["created_at"])).isoformat(),
            "shortlisted": int(rng.random() < chance),
        })
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in [("candidates", candidates), ("jobs", jobs), ("outcomes", outcomes)]:
        with open(out / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            f.writelines(json.dumps(r) + "\n" for r in rows)


if __name__ == "__main__":
    generate()