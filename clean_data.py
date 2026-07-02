import os
import pandas as pd


class DataCleaner:

    def __init__(self, df):
        self.df = df.copy()

    def remove_duplicates(self):
        duplicate_count = self.df.duplicated().sum()
        self.df.drop_duplicates(inplace=True)
        print(f"Duplicate Records Removed : {duplicate_count}")

    def handle_missing_values(self):
        # Remove rows having missing values
        missing = self.df.isnull().sum().sum()

        self.df.dropna(inplace=True)

        print(f"Missing Values Removed : {missing}")

    def validate_attendance(self):
        self.df = self.df[
            (self.df["Attendance"] >= 0) &
            (self.df["Attendance"] <= 100)
        ]

        print("Attendance validation completed.")

    def validate_study_hours(self):
        self.df = self.df[
            self.df["StudyHours"] >= 0
        ]

        print("Study Hours validation completed.")

    def validate_marks(self):
        self.df = self.df[
            (self.df["Marks"] >= 0) &
            (self.df["Marks"] <= 100)
        ]

        print("Marks validation completed.")

    def remove_invalid_entries(self):
        self.validate_attendance()
        self.validate_study_hours()
        self.validate_marks()

    def save_cleaned_data(self):

        os.makedirs("output", exist_ok=True)

        path = "output/cleaned_data.csv"

        self.df.to_csv(path, index=False)

        print(f"Cleaned dataset saved to : {path}")

    def clean_dataset(self):

        print("\n========== DATA CLEANING ==========")

        self.remove_duplicates()

        self.handle_missing_values()

        self.remove_invalid_entries()

        self.save_cleaned_data()

        return self.df