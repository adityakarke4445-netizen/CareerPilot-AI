def generate_suggestions(missing_skills):
    
    suggestions = []

    for skill in missing_skills:

        skill = skill.lower()

        if skill == "python":
            suggestions.append("Improve your Python skills and mention Python projects.")

        elif skill == "flask":
            suggestions.append("Build a Flask project and add it to your resume.")

        elif skill == "sql":
            suggestions.append("Mention SQL projects and database knowledge.")

        elif skill == "git":
            suggestions.append("Learn Git and GitHub and include them in your skills.")

        elif skill == "docker":
            suggestions.append("Learn Docker and deploy one project using Docker.")

        elif skill == "aws":
            suggestions.append("Complete an AWS Cloud Practitioner course.")

        elif skill == "javascript":
            suggestions.append("Improve JavaScript knowledge and create frontend projects.")

        elif skill == "rest":
            suggestions.append("Learn REST API development using Flask.")

        elif skill == "api":
            suggestions.append("Mention API integration projects.")

        else:
            suggestions.append(f"Consider learning {skill.title()} and adding it to your resume.")

    return suggestions