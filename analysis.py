
import pandas as pd
import json

def clean_student_data(students):

    # Remove duplicate records
    cleaned_students = students.drop_duplicates()

    # Save cleaned dataset
    cleaned_students.to_csv("cleaned_students.csv", index=False)

    print("Dataset cleaned successfully!")

    return cleaned_students


def generate_summary(students):

    subject_columns = ["Math", "Python", "Statistics", "DBMS", "English"]

    summary = {
        "Total Students": int(len(students)),
        "Total Departments": int(students["Department"].nunique()),
        "Average Attendance": float(students["Attendance_Pct"].mean()),
        "Average Marks": float(students[subject_columns].mean().mean())
    }

    # Save summary as JSON
    with open("summary.json", "w") as file:
        json.dump(summary, file, indent=4)

    print("Summary generated successfully!")

    return summary
