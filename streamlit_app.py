import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from rule_engine import validate_courses
from ranking import rank_courses
from utils.skill_gap import find_skill_gap
from utils.fuzzy_match import match_list
from llm_module import generate_advice


# ---------- PAGE ----------
st.set_page_config(page_title="AI Advisor", page_icon="🎓", layout="wide")


# ---------- STYLE ----------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    margin: 10px;
    color: black;
    box-shadow: 0px 5px 15px rgba(0,0,0,0.4);
}
.title {
    font-size:32px;
    font-weight:bold;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("<div class='title'>🎓 AI Academic Advisor Dashboard</div>", unsafe_allow_html=True)
st.markdown("### 📊 Intelligent Academic & Career Recommendation System")


# ---------- INPUT ----------
col1, col2 = st.columns(2)

with col1:
    gpa = st.text_input("🎯 GPA")
    courses = st.text_input("📚 Completed Courses (dsa,dbms)")

with col2:
    skills = st.text_input("🛠 Skills (python,statistics)")
    goal = st.text_input("🚀 Career Goal")


# ---------- BUTTON ----------
if st.button("✨ Generate Smart Advice"):

    student = {
        "gpa": float(gpa),
        "completed_courses": [c.strip().lower() for c in courses.split(",")],
        "skills": [s.strip().lower() for s in skills.split(",")],
        "career_goal": goal.strip().lower()
    }

    valid_skills = [
        "python","statistics","sql","deep learning","nlp",
        "aws","linux","security","html","css","javascript"
    ]

    valid_courses_names = ["dsa","dbms","os","networking","oops"]

    student["skills"] = match_list(student["skills"], valid_skills)
    student["completed_courses"] = match_list(student["completed_courses"], valid_courses_names)

    valid = validate_courses(student)

    if not valid:
        st.error("No valid courses found ❌")
    else:
        ranked = rank_courses(valid, student)
        gap = find_skill_gap(student)
        result = generate_advice(student, ranked[:3], gap)

        # ---------- DASHBOARD ----------
        st.markdown("## 🎯 AI Recommendation Dashboard")

        c1, c2, c3 = st.columns(3)

        # COURSES
        with c1:
            st.markdown("### 📚 Courses")
            for c in ranked[:3]:
                st.markdown(f"<div class='card'>✔ {c['course_name']}</div>", unsafe_allow_html=True)

        # SKILL GAP
        with c2:
            st.markdown("### ⚠ Skill Gap")
            if gap:
                for g in gap:
                    st.markdown(f"<div class='card'>⚠ {g}</div>", unsafe_allow_html=True)
            else:
                st.success("No skill gap 🎉")

        # SUMMARY
        with c3:
            st.markdown("### 📊 Summary")
            st.markdown(f"<div class='card'>Skills: {len(student['skills'])}<br>Missing: {len(gap)}</div>", unsafe_allow_html=True)

        # ---------- BAR CHART ----------
        st.markdown("### 📊 Skill Gap Bar Chart")
        st.info("This graph shows the missing skills required for your target career.")

        if gap:
            fig, ax = plt.subplots()
            ax.bar(gap, [1]*len(gap))
            plt.xticks(rotation=30)
            st.pyplot(fig)

        # ---------- RADAR CHART ----------
        st.markdown("### 🧠 Skill Radar Analysis")
        st.info("This radar chart compares your current skills with required skills.")

        required = gap + student["skills"]
        values = []

        for s in required:
            if s in student["skills"]:
                values.append(1)
            else:
                values.append(0)

        angles = np.linspace(0, 2*np.pi, len(required), endpoint=False)

        values = np.concatenate((values, [values[0]]))
        angles = np.concatenate((angles, [angles[0]]))

        fig2, ax2 = plt.subplots(subplot_kw={'polar': True})
        ax2.plot(angles, values)
        ax2.fill(angles, values, alpha=0.3)
        ax2.set_xticks(angles[:-1])
        ax2.set_xticklabels(required)

        st.pyplot(fig2)

        # ---------- PIE ----------
        st.markdown("### 🥧 Skill Distribution")
        st.info("This pie chart shows matched vs missing skills.")

        matched = list(set(student["skills"]) - set(gap))

        fig3, ax3 = plt.subplots()
        ax3.pie([len(matched), len(gap)], labels=["Matched", "Missing"], autopct='%1.1f%%')

        st.pyplot(fig3)

        # ---------- AI CAREER INSIGHT ----------
        st.markdown("## 🤖 AI Career Insight")

        sections = result.split("\n")

        for sec in sections:
            if len(sec.strip()) > 20:
                st.markdown(f"""
                <div class='card'>
                📌 {sec.strip()}
                </div>
                """, unsafe_allow_html=True)
                st.markdown("## 🛤 Career Roadmap")

roadmap = [
    "📘 Learn core concepts (ML, Data Structures)",
    "💻 Build 2–3 real-world projects",
    "📜 Take certifications (Coursera, Udemy)",
    "🏆 Participate in competitions (Kaggle)",
    "🚀 Apply for internships/jobs"
]

for step in roadmap:
    st.markdown(f"<div class='card'>{step}</div>", unsafe_allow_html=True)