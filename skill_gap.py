import json

def load_careers():
    with open("dataset/careers.json") as f:
        return json.load(f)

def find_skill_gap(student):
    careers = load_careers()

    student_skills = [s.strip().lower() for s in student["skills"]]
    goal = student["career_goal"].strip().lower()

    for c in careers:
        if c["career"].strip().lower() == goal:

            required = [r.strip().lower() for r in c["required_skills"]]

            gap = [r for r in required if r not in student_skills]

            return gap

    return []