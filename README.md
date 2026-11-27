
# Personal Job Application Tracker

A Python-based application for managing job applications, tracking interview schedules, and monitoring application progress.

## Features

- Add job applications.
- View all applications.
- Search by company, job title, or location.
- Update application status.
- Schedule interviews.
- Add personal notes.
- Filter applications by status.
- Delete applications.
- View application statistics.
- Store data using JSON.

## Technologies Used

- Python
- JSON
- File Handling
- Object-Oriented Programming
- Date and Time Module

## Project Structure

```text
Job_Application_Tracker/
│
├── main.py
├── job_manager.py
├── storage.py
├── jobs.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Job_Application_Tracker.git
```

### 2. Open the project folder

```bash
cd Day397_Job_Application_Tracker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Run the application

```bash
python main.py
```

No external packages are required.

## How to Use

1. Select Add Job Application.
2. Enter company and job details.
3. Enter the application date.
4. View saved applications.
5. Update the application status.
6. Schedule an interview.
7. Add notes about the application.
8. View application statistics.

## Available Application Statuses

- Applied
- Under Review
- Interview Scheduled
- Selected
- Rejected
- Withdrawn

## Sample Application

```text
Company: ABC Technologies
Job Title: Python Developer
Location: Mumbai
Salary: 3-4 LPA
Job Type: Full-time
Applied Date: 2026-11-27
Status: Applied
```

## Learning Objectives

- Understand Python OOP concepts.
- Implement CRUD operations.
- Work with JSON data.
- Perform searching and filtering.
- Validate dates.
- Handle application records.
- Generate basic statistics.

## Future Improvements

- Add a graphical interface using Tkinter.
- Export applications to Excel.
- Add email reminders.
- Create interview calendar.
- Generate PDF application reports.
- Develop a Django web version.

## Author

Python Developer

## License

Created for educational and learning purposes.
