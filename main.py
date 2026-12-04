from datetime import date

from src.cb8_faculty.orchestrator import run_cb8_faculty_pipeline


def main():

    print("Starting CBM008...")

    run_cb8_faculty_pipeline(
        term_code="202710",
        start_date=date(2026, 9, 1),
        end_date=date(2027, 1, 15),
    )


if __name__ == "__main__":
    main()