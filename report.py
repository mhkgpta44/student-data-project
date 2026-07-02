import os
import pandas as pd


class ReportGenerator:

    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("output", exist_ok=True)

    def generate_report(self):

        total_students = len(self.df)
        passed_students = len(self.df[self.df["Result"] == "Pass"])
        failed_students = len(self.df[self.df["Result"] == "Fail"])

        highest_marks = self.df["Marks"].max()
        lowest_marks = self.df["Marks"].min()

        average_marks = round(self.df["Marks"].mean(), 2)
        average_attendance = round(self.df["Attendance"].mean(), 2)

        grade_distribution = self.df["Grade"].value_counts()

        report = {
            "Total Students": total_students,
            "Passed Students": passed_students,
            "Failed Students": failed_students,
            "Highest Marks": highest_marks,
            "Lowest Marks": lowest_marks,
            "Average Marks": average_marks,
            "Average Attendance": average_attendance
        }

        report_df = pd.DataFrame(report.items(), columns=["Metric", "Value"])

        grade_df = pd.DataFrame(
            grade_distribution.items(),
            columns=["Grade", "Number of Students"]
        )

        report_df.to_csv("output/report.csv", index=False)

        grade_df.to_csv("output/grade_distribution.csv", index=False)

        print("\n========== FINAL REPORT ==========")
        print(report_df)

        print("\n========== GRADE DISTRIBUTION ==========")
        print(grade_df)

        print("\nReport generated successfully.")