def recommend_companies(resume_text):
    
    resume = resume_text.lower()

    companies = {

        "TCS": [
            "python",
            "java",
            "sql",
            "git",
            "html",
            "css"
        ],

        "Infosys": [
            "python",
            "flask",
            "sql",
            "html",
            "css",
            "javascript"
        ],

        "Accenture": [
            "python",
            "rest",
            "api",
            "docker",
            "git"
        ],

        "Capgemini": [
            "java",
            "sql",
            "spring",
            "html"
        ],

        "IBM": [
            "python",
            "machine learning",
            "sql",
            "aws"
        ]

    }

    result = []

    for company, skills in companies.items():

        matched = 0

        for skill in skills:

            if skill in resume:
                matched += 1

        percentage = round((matched / len(skills)) * 100)

        result.append({
            "company": company,
            "match": percentage
        })

    result.sort(key=lambda x: x["match"], reverse=True)

    return result