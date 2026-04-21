import json

def load_courses():
    with open("dataset/courses.json") as f:
        return json.load(f)

def validate_courses(student):
    courses = load_courses()
    valid = []

    student_courses = [c.lower() for c in student["completed_courses"]]

    for c in courses:
        if student["gpa"] < c["min_gpa"]:
            continue

        prereq = [p.lower() for p in c["prerequisite"]]

        if not all(p in student_courses for p in prereq):
            continue

        valid.append(c)

    return valid