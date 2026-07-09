from utils.ats import calculate_ats_score
from utils.skills import find_missing_skills
from utils.suggestions import generate_suggestions
from utils.rating import calculate_resume_rating
from utils.roles import recommend_roles
from flask import Flask, render_template, request
from utils.companies import recommend_companies
from utils.interview import generate_interview_questions
from utils.resume_parser import extract_resume_details
from database.database import init_db, save_analysis, get_history
from utils.pdf_report import generate_pdf
import os
from utils.pdf_reader import extract_text

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/history")
def history():

    history_data = get_history()

    return render_template(
        "history.html",
        history_data=history_data
    )

from flask import send_file

@app.route("/download_report")
def download_report():

    filename = "CareerPilot_Report.pdf"

    generate_pdf(
        filename,
        resume_details=app.config["resume_details"],
        ats_score=app.config["ats_score"],
        resume_rating=app.config["resume_rating"],
        missing_skills=app.config["missing_skills"],
        suggestions=app.config["suggestions"],
        recommended_roles=app.config["recommended_roles"]
    )

    return send_file(
        filename,
        as_attachment=True
    )

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files["resume"]

        if file.filename != "":

            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

            file.save(filepath)

            resume_text = extract_text(filepath)

            resume_details = extract_resume_details(resume_text)

            job_description = request.form["job_description"]
            
            ats_score = calculate_ats_score(resume_text, job_description)

            missing_skills = find_missing_skills(resume_text, job_description)

            suggestions = generate_suggestions(missing_skills)

            resume_rating = calculate_resume_rating(ats_score)

            recommended_roles = recommend_roles(resume_text)

            recommended_companies = recommend_companies(resume_text)

            interview_questions = generate_interview_questions(resume_text)

            skills_found = len(resume_details["skills"])
            
            missing_count = len(missing_skills)
            save_analysis(
                resume_details["name"],
                resume_details["email"],
                ats_score,
                resume_rating,
                recommended_roles[0] if recommended_roles else "Not Available"
            )
            app.config["resume_details"] = resume_details
            app.config["ats_score"] = ats_score
            app.config["resume_rating"] = resume_rating
            app.config["missing_skills"] = missing_skills
            app.config["suggestions"] = suggestions
            app.config["recommended_roles"] = recommended_roles

            return render_template(
            "dashboard.html",
            ats_score=ats_score,

            resume_rating=resume_rating,
            
            missing_skills=missing_skills,

            suggestions=suggestions,

            recommended_roles=recommended_roles,

            recommended_companies=recommended_companies,

            interview_questions=interview_questions,

            resume_details=resume_details,

            skills_found=skills_found,
            
            missing_count=missing_count,
 
            resume_text=resume_text,
            
            job_description=job_description
            
            )
   
    return render_template("upload.html")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)