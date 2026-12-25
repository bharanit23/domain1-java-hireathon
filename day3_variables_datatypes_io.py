"""Day 3 — Variables, Data Types & Input/Output Practice (Domain 1)."""


def run_demo() -> None:
    print("=" * 62)
    print("DAY 3 — VARIABLES, DATA TYPES & FORMATTED I/O")
    print("=" * 62)

    # Task 1: Core variable types
    candidate_name = "Sample Applicant"
    years_exp = 2
    assessment_score = 86.75
    shortlisted = True

    print("[Task 1] Variable Types")
    for label, val in [
        ("candidate_name", candidate_name),
        ("years_exp", years_exp),
        ("assessment_score", assessment_score),
        ("shortlisted", shortlisted),
    ]:
        print(f"  {label:<18} = {val!r:<22} ({type(val).__name__})")

    # Task 2: Type conversion & numeric arithmetic
    raw_scores = ["78", "84", "91.5", "88"]
    numeric_scores = [float(s) for s in raw_scores]
    avg_score = sum(numeric_scores) / len(numeric_scores)
    print("\n[Task 2] Type Conversion & Summary")
    print(f"  Raw strings   : {raw_scores}")
    print(f"  Parsed floats : {numeric_scores}")
    print(f"  Total / Avg   : {sum(numeric_scores):.2f} / {avg_score:.2f}")

    # Task 3: String processing & formatting
    skills_raw = "  java, python, sql, git, python  "
    unique_skills = sorted({s.strip().title() for s in skills_raw.split(",") if s.strip()})
    print("\n[Task 3] String Cleaning & Normalization")
    print(f"  Raw input     : {skills_raw!r}")
    print(f"  Normalized    : {unique_skills}")

    # Task 4: Simulated interactive I/O summary card
    batch_code = "BIT-2026-W1"
    hours_logged = 8.5
    tasks_completed = 5
    print("\n[Task 4] Formatted Weekly Input/Output Record")
    print(f"  Batch: {batch_code} | Tasks: {tasks_completed} | Hours: {hours_logged:.1f} h | Avg/Task: {hours_logged/tasks_completed:.2f} h")
    print("=" * 62)


if __name__ == "__main__":
    run_demo()
