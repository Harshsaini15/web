from rule_engine import validate_courses
from ranking import rank_courses
from utils.skill_gap import find_skill_gap
from llm_module import generate_advice

student = {
    "name": "Rahul",
    "gpa": 8.2,
    "completed_courses": ["DSA", "DBMS"],
    "skills": ["Python", "Statistics"],
    "career_goal": "ML Engineer"
}

# Step 1: Rule validation
valid_courses = validate_courses(student)

# Step 2: Ranking
ranked_courses = rank_courses(valid_courses, student)

# Step 3: Skill gap
gap = find_skill_gap(student)

# Step 4: LLM reasoning
result = generate_advice(student, ranked_courses[:3], gap)

print("\n🎯 FINAL OUTPUT:\n")
print(result)