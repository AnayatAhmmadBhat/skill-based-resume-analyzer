from PyPDF2 import PdfReader
import re

# Step 1: Predefined Skills List
skills_list = ["python", "java", "c++", "html", "css", "javascript", "sql", "react"]

# Step 2: Read Resume PDF
def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

# Step 3: Extract Skills
def extract_skills(text):
    found_skills = []
    for skill in skills_list:
        if re.search(skill, text):
            found_skills.append(skill)
    return found_skills

# Step 4: Match with Job Description
def calculate_match(resume_skills, jd_skills):
    common = set(resume_skills) & set(jd_skills)
    match_percentage = (len(common) / len(jd_skills)) * 100 if jd_skills else 0
    return common, match_percentage


# -------- MAIN PROGRAM --------
resume_path = input("Enter Resume PDF Path: ")
resume_text = extract_text_from_pdf(resume_path)

resume_skills = extract_skills(resume_text)

job_description = input("Enter Job Description Skills (comma separated): ").lower()
jd_skills = [skill.strip() for skill in job_description.split(",")]

matched_skills, percentage = calculate_match(resume_skills, jd_skills)

print("\nMatched Skills:", matched_skills)
print("Match Percentage:", round(percentage, 2), "%")