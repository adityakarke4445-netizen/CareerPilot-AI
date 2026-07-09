def recommend_roles(resume_text):
    
    text = resume_text.lower()

    roles = []

    if "python" in text:
        roles.append("Python Developer")

    if "flask" in text:
        roles.append("Backend Developer")

    if "html" in text or "css" in text or "javascript" in text:
        roles.append("Frontend Developer")

    if "sql" in text:
        roles.append("Database Developer")

    if "java" in text:
        roles.append("Java Developer")

    if "machine learning" in text or "tensorflow" in text:
        roles.append("AI / Machine Learning Engineer")

    if len(roles) == 0:
        roles.append("Software Engineer")

    return roles