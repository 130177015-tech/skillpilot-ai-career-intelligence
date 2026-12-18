
from data_loader import load_job_data
from student_profile import create_student_profile


def calculate_job_match(student_skills, required_skills):

    required = [
        skill.strip()
        for skill in required_skills.split(";")
        if skill.strip()
    ]

    student = {skill.casefold() for skill in student_skills}

    matched = [
        skill for skill in required
        if skill.casefold() in student
    ]

    missing = [
        skill for skill in required
        if skill.casefold() not in student
    ]

    score = (
        round(len(matched) / len(required) * 100, 2)
        if required else 0
    )

    return {
        "score": score,
        "matched_skills": matched,
        "missing_skills": missing
    }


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

    jobs = load_job_data()

    results = []

    for _, job in jobs.iterrows():

        match = calculate_job_match(
            student["skills"],
            job["required_skills"]
        )

        results.append({
            "job_role": job["job_role"],
            "location": job["location"],
            "score": match["score"],
            "matched": match["matched_skills"],
            "missing": match["missing_skills"]
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    print("\nSKILLPILOT AI - JOB MATCHING RESULTS")
    print("=" * 50)

    for index, result in enumerate(results, start=1):

        print(f"\n{index}. {result['job_role']}")
        print(f"Location: {result['location']}")
        print(f"Match Score: {result['score']}%")

        print("Matched Skills:", ", ".join(result["matched"]))
        print("Missing Skills:", ", ".join(result["missing"]))

    print("\nJob matching completed successfully!")
