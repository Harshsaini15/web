from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "google/flan-t5-base"   # use large if system supports

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def generate_advice(student, courses, gap):
    try:
        course_names = [c["course_name"] for c in courses]

        prompt = f"""
You are a senior career advisor.

Give a detailed, meaningful explanation.

Do NOT repeat headings.
Do NOT list numbers.

Explain in natural paragraphs:

- Why these courses are good
- How skills match
- What skills to improve
- Suggest projects & certifications
- Give final career advice

Student:
Skills: {student['skills']}
Goal: {student['career_goal']}
Courses: {course_names}
Missing Skills: {gap}

Explain clearly:

- Why these courses are best for the student
- How the student’s current skills support these courses
- What important skills are missing and how to improve them
- Suggest 2–3 practical steps (projects, certifications, learning path)
- Give final career advice

Write in paragraph format (not bullet headings).
Make it professional and realistic.
"""

        inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

        outputs = model.generate(
            **inputs,
            max_length=250,
            temperature=0.5,
            do_sample=True
        )

        result = tokenizer.decode(outputs[0], skip_special_tokens=True)

        return result if result.strip() else "AI could not generate response."

    except Exception as e:
        return f"Error: {str(e)}"