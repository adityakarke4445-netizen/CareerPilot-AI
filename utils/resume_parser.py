import re


def extract_resume_details(resume_text):

    details = {}

    # -------------------------------
    # Email
    # -------------------------------

    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)

    details["email"] = email.group(0) if email else "Not Found"

    # -------------------------------
    # Phone
    # -------------------------------

    phone = re.search(r'(\+91[- ]?)?[6-9]\d{9}', resume_text)

    details["phone"] = phone.group(0) if phone else "Not Found"

    # -------------------------------
    # Name
    # Assume first non-empty line
    # -------------------------------

    lines = [line.strip() for line in resume_text.split("\n") if line.strip()]

    details["name"] = lines[0] if lines else "Not Found"

    # -------------------------------
    # Education
    # -------------------------------

    education = []

    keywords = [
        "b.tech",
        "bachelor",
        "diploma",
        "engineering",
        "university",
        "college"
    ]

    for line in lines:

        for word in keywords:

            if word.lower() in line.lower():

                education.append(line)

                break

    details["education"] = education

    # -------------------------------
    # Skills
    # -------------------------------

    skills = []

    skill_list = [
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Flask",
        "FastAPI",
        "Machine Learning",
        "Docker",
        "Git",
        "AWS",
        "Bootstrap",
        "SQLite",
        "MySQL"
    ]

    text = resume_text.lower()

    for skill in skill_list:

        if skill.lower() in text:

            skills.append(skill)

    details["skills"] = skills

    # -------------------------------
    # Projects
    # -------------------------------

    projects = []

    for line in lines:

        if "project" in line.lower():

            projects.append(line)

    details["projects"] = projects

    return details