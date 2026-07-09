def calculate_resume_rating(ats_score):
    
    if ats_score >= 90:
        return "⭐⭐⭐⭐⭐"

    elif ats_score >= 75:
        return "⭐⭐⭐⭐☆"

    elif ats_score >= 60:
        return "⭐⭐⭐☆☆"

    elif ats_score >= 40:
        return "⭐⭐☆☆☆"

    else:
        return "⭐☆☆☆☆"