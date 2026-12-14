
import pandas as pd

def load_student_data():
    try:
        students = pd.read_csv("student_performance.csv")
        departments = pd.read_csv("department_info.csv")

        print("Student and Department datasets loaded successfully!")

        return students, departments

    except FileNotFoundError as e:
        print("File not found:", e)
        return None, None

    except Exception as e:
        print("Error while loading data:", e)
        return None, None
