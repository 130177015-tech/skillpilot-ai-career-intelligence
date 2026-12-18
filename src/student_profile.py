
from skill_extractor import extract_skills


def create_student_profile(name, education, resume_text):

    skills = extract_skills(resume_text)

    profile = {
        "name": name,
        "education": education,
        "skills": skills,
        "total_skills": len(skills)
    }

    return profile


if __name__ == "__main__":

    resume = """
    Data Science student with knowledge of
    Python, SQL, Machine Learning, Statistics,
    Pandas, NumPy, Power BI, Git and Generative AI.
    """

    student = create_student_profile(
        "Grace",
        "Integrated M.Sc. Data Science",
        resume
    )

    print("SKILLPILOT AI - STUDENT PROFILE")
    print("=" * 40)

    print("Name:", student["name"])
    print("Education:", student["education"])
    print("\nSkills:")

    for skill in student["skills"]:
        print("-", skill)

    print("\nTotal Skills:", student["total_skills"])
