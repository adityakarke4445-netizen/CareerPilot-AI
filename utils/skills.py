import re

def find_missing_skills(resume_text, job_description):

    resume = resume_text.lower()

    words = re.findall(r"[a-zA-Z+#.]+", job_description.lower())

    stop_words = {
        "and","or","the","a","an","to","for","of","with",
        "required","requirements","skills","skill","experience",
        "developer","job","role","knowledge"
    }

    missing = []

    for word in words:

        if word in stop_words:
            continue

        if len(word) < 3:
            continue

        if word not in resume:

            if word not in missing:

                missing.append(word)

    return missing