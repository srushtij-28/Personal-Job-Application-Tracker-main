from datetime import datetime
from storage import load_jobs, save_jobs


class JobManager:

    STATUSES = [
        "Applied",
        "Under Review",
        "Interview Scheduled",
        "Selected",
        "Rejected",
        "Withdrawn"
    ]

    def __init__(self):
        self.jobs = load_jobs()

    def generate_id(self):
        if not self.jobs:
            return 1

        return max(job["id"] for job in self.jobs) + 1

    def add_job(self, company, title, location, salary, job_type, applied_date):
        job = {
            "id": self.generate_id(),
            "company": company,
            "title": title,
            "location": location,
            "salary": salary,
            "job_type": job_type,
            "applied_date": applied_date,
            "status": "Applied",
            "interview_date": "",
            "notes": ""
        }

        self.jobs.append(job)
        save_jobs(self.jobs)

        print("\nJob application added successfully!")

    def view_jobs(self, records=None):
        if records is None:
            records = self.jobs

        if not records:
            print("\nNo job applications found.")
            return

        for job in records:
            print("\n" + "=" * 45)
            print(f"ID             : {job['id']}")
            print(f"Company        : {job['company']}")
            print(f"Job Title      : {job['title']}")
            print(f"Location       : {job['location']}")
            print(f"Salary         : {job['salary']}")
            print(f"Job Type       : {job['job_type']}")
            print(f"Applied Date   : {job['applied_date']}")
            print(f"Status         : {job['status']}")
            print(f"Interview Date : {job['interview_date'] or 'Not scheduled'}")
            print(f"Notes          : {job['notes'] or 'None'}")

    def find_job(self, job_id):
        for job in self.jobs:
            if job["id"] == job_id:
                return job

        return None

    def search_jobs(self, keyword):
        keyword = keyword.lower()

        results = [
            job for job in self.jobs
            if keyword in job["company"].lower()
            or keyword in job["title"].lower()
            or keyword in job["location"].lower()
        ]

        self.view_jobs(results)

    def filter_by_status(self, status):
        results = [
            job for job in self.jobs
            if job["status"].lower() == status.lower()
        ]

        self.view_jobs(results)

    def update_status(self, job_id, status):
        job = self.find_job(job_id)

        if not job:
            print("\nJob application not found.")
            return

        if status not in self.STATUSES:
            print("\nInvalid application status.")
            return

        job["status"] = status
        save_jobs(self.jobs)

        print("\nApplication status updated successfully!")

    def schedule_interview(self, job_id, interview_date):
        job = self.find_job(job_id)

        if not job:
            print("\nJob application not found.")
            return

        try:
            datetime.strptime(interview_date, "%Y-%m-%d")
        except ValueError:
            print("\nInvalid date. Use YYYY-MM-DD.")
            return

        job["interview_date"] = interview_date
        job["status"] = "Interview Scheduled"

        save_jobs(self.jobs)

        print("\nInterview scheduled successfully!")

    def update_notes(self, job_id, notes):
        job = self.find_job(job_id)

        if not job:
            print("\nJob application not found.")
            return

        job["notes"] = notes
        save_jobs(self.jobs)

        print("\nNotes updated successfully!")

    def delete_job(self, job_id):
        job = self.find_job(job_id)

        if not job:
            print("\nJob application not found.")
            return

        self.jobs.remove(job)
        save_jobs(self.jobs)

        print("\nJob application deleted successfully!")

    def show_statistics(self):
        if not self.jobs:
            print("\nNo applications available for statistics.")
            return

        total = len(self.jobs)

        print("\n========== APPLICATION STATISTICS ==========")
        print(f"Total Applications: {total}")

        for status in self.STATUSES:
            count = sum(
                1 for job in self.jobs
                if job["status"] == status
            )

            percentage = (count / total) * 100

            print(f"{status}: {count} ({percentage:.1f}%)")
