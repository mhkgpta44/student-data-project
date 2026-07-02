import os
import pandas as pd


class DataAnalyzer:

    def __init__(self, df):
        self.df = df.copy()
        os.makedirs("output", exist_ok=True)

    # -----------------------------
    # Module 5 : Data Filtering
    # -----------------------------

    def filter_data(self):

        toppers = self.df[self.df["Marks"] >= 90]
        failed = self.df[self.df["Result"] == "Fail"]
        low_attendance = self.df[self.df["Attendance"] < 75]
        study_more = self.df[self.df["StudyHours"] > 8]

        toppers.to_csv("output/toppers.csv", index=False)
        failed.to_csv("output/failed_students.csv", index=False)

        print("\n===== FILTERED DATA =====")
        print("Top Performing Students :", len(toppers))
        print("Failed Students :", len(failed))
        print("Attendance Below 75% :", len(low_attendance))
        print("Study Hours > 8 :", len(study_more))

    # -----------------------------
    # Module 6 : Data Analysis
    # -----------------------------

    def data_analysis(self):

        print("\n===== DATA ANALYSIS =====")

        print("Average Marks :", self.df["Marks"].mean())
        print("Highest Marks :", self.df["Marks"].max())
        print("Lowest Marks :", self.df["Marks"].min())

        print("Average Attendance :", self.df["Attendance"].mean())
        print("Average Study Hours :", self.df["StudyHours"].mean())

        pass_percentage = (
            (self.df["Result"] == "Pass").mean() * 100
        )

        fail_percentage = (
            (self.df["Result"] == "Fail").mean() * 100
        )

        print("Pass Percentage :", round(pass_percentage, 2), "%")
        print("Fail Percentage :", round(fail_percentage, 2), "%")

        print("\nGrade Distribution")
        print(self.df["Grade"].value_counts())

    # -----------------------------
    # Module 7 : Sorting
    # -----------------------------

    def sorting(self):

        print("\n===== SORT BY MARKS =====")
        print(self.df.sort_values(by="Marks", ascending=False).head())

        print("\n===== SORT BY ATTENDANCE =====")
        print(self.df.sort_values(by="Attendance", ascending=False).head())

        print("\n===== SORT BY STUDY HOURS =====")
        print(self.df.sort_values(by="StudyHours", ascending=False).head())

    # -----------------------------
    # Module 8 : Grouping
    # -----------------------------

    def grouping(self):

        print("\n===== AVERAGE MARKS BY GRADE =====")
        print(self.df.groupby("Grade")["Marks"].mean())

        print("\n===== STUDENTS IN EACH GRADE =====")
        print(self.df.groupby("Grade").size())

        print("\n===== AVERAGE ATTENDANCE BY GRADE =====")
        print(self.df.groupby("Grade")["Attendance"].mean())

    # -----------------------------
    # Module 9 : Statistical Analysis
    # -----------------------------

    def statistics(self):

        print("\n===== STATISTICAL ANALYSIS =====")

        print("Mean")
        print(self.df.mean(numeric_only=True))

        print("\nMedian")
        print(self.df.median(numeric_only=True))

        print("\nMode")
        print(self.df.mode().iloc[0])

        print("\nStandard Deviation")
        print(self.df.std(numeric_only=True))

        print("\nVariance")
        print(self.df.var(numeric_only=True))

        print("\nCorrelation Matrix")
        print(self.df.corr(numeric_only=True))

    # -----------------------------
    # Run Everything
    # -----------------------------

    def analyze(self):

        self.filter_data()
        self.data_analysis()
        self.sorting()
        self.grouping()
        self.statistics()