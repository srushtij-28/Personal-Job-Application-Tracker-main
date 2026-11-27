from datetime import datetime
from job_manager import JobManager

manager = JobManager()


def get_job_id():
    try:
        return int(input("Enter Job ID: "))
    except ValueError:
        print("Please enter a valid numeric ID.")
        return None


def get_date(prompt):
    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def add_job():
    print("\n========== ADD JOB APPLICATION ==========")

    company = input("Company name: ").strip()
    title = input("Job title: ").strip()
    location = input("Job location: ").strip()
    salary = input("Expected salary: ").strip()
    job_type = input("Job type (Full-time/Part-time/Internship): ").strip()

    if not all([company, title, location, salary, job_type]):
        print("\nAll fields are required.")
        return

    applied_date = get_date("Applied date (YYYY-MM-DD): ")

    manager.add_job(
        company,
        title,
        location,
        salary,
        job_type,
        applied_date
    )


def update_status():
    print("\n========== UPDATE APPLICATION STATUS ==========")

    job_id = get_job_id()

    if job_id is None:
        return

    print("\nAvailable statuses:")

    for index, status in enumerate(manager.STATUSES, start=1):
        print(f"{index}. {status}")

    try:
        choice = int(input("Select status number: "))

        if 1 <= choice <= len(manager.STATUSES):
            manager.update_status(job_id, manager.STATUSES[choice - 1])
        else:
            print("Invalid status selection.")

    except ValueError:
        print("Please enter a valid number.")


def schedule_interview():
    print("\n========== SCHEDULE INTERVIEW ==========")

    job_id = get_job_id()

    if job_id is None:
        return

    interview_date = get_date("Interview date (YYYY-MM-DD): ")

    manager.schedule_interview(job_id, interview_date)


def update_notes():
    print("\n========== UPDATE JOB NOTES ==========")

    job_id = get_job_id()

    if job_id is None:
        return

    notes = input("Enter your notes: ").strip()
    manager.update_notes(job_id, notes)


def search_jobs():
    keyword = input("\nEnter company, job title, or location: ").strip()

    if keyword:
        manager.search_jobs(keyword)
    else:
        print("Search keyword cannot be empty.")


def filter_jobs():
    print("\nAvailable statuses:")

    for index, status in enumerate(manager.STATUSES, start=1):
        print(f"{index}. {status}")

    try:
        choice = int(input("Select status number: "))

        if 1 <= choice <= len(manager.STATUSES):
            status = manager.STATUSES[choice - 1]
            manager.filter_by_status(status)
        else:
            print("Invalid selection.")

    except ValueError:
        print("Please enter a valid number.")


def delete_job():
    job_id = get_job_id()

    if job_id is None:
        return

    confirmation = input(
        "Are you sure you want to delete this application? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        manager.delete_job(job_id)
    else:
        print("Deletion cancelled.")


def main():
    while True:
        print("\n" + "=" * 48)
        print("         PERSONAL JOB APPLICATION TRACKER")
        print("=" * 48)

        print("1. Add Job Application")
        print("2. View All Applications")
        print("3. Search Applications")
        print("4. Filter by Status")
        print("5. Update Application Status")
        print("6. Schedule Interview")
        print("7. Update Notes")
        print("8. Delete Application")
        print("9. View Statistics")
        print("10. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_job()

        elif choice == "2":
            manager.view_jobs()

        elif choice == "3":
            search_jobs()

        elif choice == "4":
            filter_jobs()

        elif choice == "5":
            update_status()

        elif choice == "6":
            schedule_interview()

        elif choice == "7":
            update_notes()

        elif choice == "8":
            delete_job()

        elif choice == "9":
            manager.show_statistics()

        elif choice == "10":
            print("\nThank you for using Job Application Tracker!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
