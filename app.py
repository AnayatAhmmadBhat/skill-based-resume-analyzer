import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
from flask import Flask, render_template, request
from PyPDF2 import PdfReader
import re

app = Flask(__name__)

skills_list = ["python", "java", "c++", "html", "css", "javascript", "sql", "react"]

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def extract_skills(text):
    found_skills = []
    for skill in skills_list:
        if re.search(skill, text):
            found_skills.append(skill)
    return found_skills

@app.route("/", methods=["GET", "POST"])
def index():
    matched_skills = []
    percentage = 0

    if request.method == "POST":
        resume = request.files["resume"]
        jd = request.form["jd"].lower()
        jd_skills = [skill.strip() for skill in jd.split(",")]

        text = extract_text_from_pdf(resume)
        resume_skills = extract_skills(text)

        common = set(resume_skills) & set(jd_skills)
        percentage = (len(common) / len(jd_skills)) * 100 if jd_skills else 0
        matched_skills = list(common)

    return render_template("index.html", matched_skills=matched_skills, percentage=round(percentage,2))

if __name__ == "__main__":
    app.run(debug=True)