import json
import os
import re


def load_skills():

    current_dir = os.path.dirname(__file__)

    skills_file = os.path.join(current_dir, "..", "data", "skills.json")

    with open(skills_file, "r") as file:

        return json.load(file)


def calculate_ats_score(resume_text, job_description):

    resume = resume_text.lower()

    job = job_description.lower()

    skills = load_skills()

    total_weight = 0

    matched_weight = 0

    # Weighted Skill Matching

    for skill, weight in skills.items():

        total_weight += weight

        if skill.lower() in resume and skill.lower() in job:

            matched_weight += weight

    if total_weight == 0:

        score = 0

    else:

        score = (matched_weight / total_weight) * 70

    # Education

    if any(word in resume for word in ["b.tech", "bachelor", "diploma"]):

        score += 10

    # Projects

    if "project" in resume:

        score += 10

    # Internship / Experience

    if any(word in resume for word in ["internship", "experience"]):

        score += 5

    # Certifications

    if any(word in resume for word in ["certificate", "certification"]):

        score += 5

    if score > 100:

        score = 100

    return round(score, 2)