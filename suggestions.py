
def generate_suggestions(missing_skills):

    suggestions = []

    if not missing_skills:
        return ["Great! All listed job skills were found in the resume."]

    for skill in missing_skills:

        suggestions.append(
            f"Improve your knowledge of {skill.title()} "
            f"and add relevant project experience to your resume."
        )

    return suggestions
