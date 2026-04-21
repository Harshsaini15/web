def rank_courses(courses, student):
    return sorted(
        courses,
        key=lambda c: len(set(c["skills_required"]) & set(student["skills"])),
        reverse=True
    )