
import re

SKILL_DATABASE = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Statistics",
    "Pandas",
    "NumPy",
    "Excel",
    "Power BI",
    "OOP",
    "Git",
    "APIs",
    "TensorFlow",
    "ETL",
    "Spark",
    "Cloud Computing",
    "NLP",
    "Generative AI",
    "Communication"
]


def extract_skills(resume_text):
    """Extract recognized skills from resume text."""
    found_skills = []

    for skill in SKILL_DATABASE:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, resume_text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


if __name__ == "__main__":

    sample_resume = """
    I am a Data Science student.
    I know Python, SQL, Machine Learning,
    Pandas, NumPy, Statistics and Power BI.
    I have knowledge of Git and Generative AI.
    """

    skills = extract_skills(sample_resume)

    print("SKILLPILOT AI - RESUME SKILL EXTRACTION")
    print("=" * 45)

    print("\nExtracted Skills:")

    for skill in skills:
        print("-", skill)

    print("\nTotal Skills Found:", len(skills))
