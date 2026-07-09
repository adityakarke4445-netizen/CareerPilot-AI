def generate_interview_questions(resume_text):

    text = resume_text.lower()

    questions = []

    if "python" in text:

        questions.extend([

            "What is Python?",

            "Explain OOP in Python.",

            "Difference between List and Tuple?"

        ])

    if "flask" in text:

        questions.extend([

            "What is Flask?",

            "Explain Flask Routing.",

            "Difference between GET and POST?"

        ])

    if "sql" in text:

        questions.extend([

            "What is SQL?",

            "Explain INNER JOIN.",

            "Difference between DELETE and TRUNCATE?"

        ])

    if "html" in text:

        questions.extend([

            "What is HTML?",

            "Difference between HTML and HTML5?"

        ])

    if "css" in text:

        questions.extend([

            "What is Flexbox?",

            "Difference between Grid and Flexbox?"

        ])

    if len(questions) == 0:

        questions.append("Tell me about yourself.")

    return questions