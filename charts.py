
import matplotlib.pyplot as plt

def create_dashboard(students):

    fig, axes = plt.subplots(2, 3, figsize=(16, 10))

    # 1. Department-wise Average Marks
    dept_avg = students.groupby("Department")["Average"].mean()
    axes[0, 0].bar(dept_avg.index, dept_avg.values)
    axes[0, 0].set_title("Average Marks by Department")
    axes[0, 0].tick_params(axis="x", rotation=45)

    # 2. Average Marks Distribution
    axes[0, 1].hist(students["Average"].dropna(), bins=10)
    axes[0, 1].set_title("Average Marks Distribution")

    # 3. Study Hours vs Average Marks
    axes[0, 2].scatter(
        students["Study_Hours_Per_Week"],
        students["Average"]
    )
    axes[0, 2].set_title("Study Hours vs Average")

    # 4. Subject-wise Marks
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]
    students[subjects].boxplot(ax=axes[1, 0])
    axes[1, 0].set_title("Subject-wise Marks")

    # 5. Grade Distribution
    students["Grade"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", ax=axes[1, 1]
    )
    axes[1, 1].set_title("Grade Distribution")
    axes[1, 1].set_ylabel("")

    # 6. Average Marks by Exam Date
    date_avg = students.groupby("Exam_Date")["Average"].mean()
    axes[1, 2].plot(date_avg.index, date_avg.values, marker="o")
    axes[1, 2].set_title("Average Marks by Exam Date")
    axes[1, 2].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("student_dashboard.png")
    plt.show()
