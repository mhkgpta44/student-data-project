import pandas as pd


class DataTransformer:

    def __init__(self, df):
        self.df = df.copy()

    def assign_grade(self):

        def grade(mark):
            if mark >= 90:
                return "A"
            elif mark >= 80:
                return "B"
            elif mark >= 70:
                return "C"
            elif mark >= 60:
                return "D"
            else:
                return "F"

        self.df["Grade"] = self.df["Marks"].apply(grade)

    def assign_result(self):
        self.df["Result"] = self.df["Marks"].apply(
            lambda x: "Pass" if x >= 40 else "Fail"
        )

    def performance_score(self):
        self.df["PerformanceScore"] = (
            (self.df["Marks"] * 0.6) +
            (self.df["Attendance"] * 0.3) +
            (self.df["StudyHours"] * 0.1)
        ).round(2)

    def transform_data(self):

        print("\n========== DATA TRANSFORMATION ==========")

        self.assign_grade()

        self.assign_result()

        self.performance_score()

        print("Grade column created.")
        print("Result column created.")
        print("Performance Score column created.")

        return self.df