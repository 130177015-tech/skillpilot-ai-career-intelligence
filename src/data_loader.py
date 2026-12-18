
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "sample_jobs.csv"


def load_job_data():
    """Load job descriptions from the CSV dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    jobs = pd.read_csv(DATA_PATH)
    return jobs


if __name__ == "__main__":
    jobs = load_job_data()

    print("SKILLPILOT AI")
    print("=" * 40)
    print("\nAvailable Job Roles:")
    print(jobs[["job_id", "job_role", "location"]])
    print("\nTotal Job Records:", len(jobs))
    print("\nDataset loaded successfully!")
