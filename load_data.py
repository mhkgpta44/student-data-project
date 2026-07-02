import pandas as pd


class DataLoader:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    def load_data(self):
        """Load CSV dataset"""
        try:
            self.df = pd.read_csv(self.file_path)
            print("✅ Dataset Loaded Successfully")
            return self.df
        except Exception as e:
            print("Error:", e)
            return None

    def first_five_records(self):
        print("\n===== First Five Records =====")
        print(self.df.head())

    def last_five_records(self):
        print("\n===== Last Five Records =====")
        print(self.df.tail())

    def dataset_shape(self):
        print("\n===== Dataset Shape =====")
        print("Rows :", self.df.shape[0])
        print("Columns :", self.df.shape[1])

    def column_names(self):
        print("\n===== Column Names =====")
        print(self.df.columns.tolist())

    def data_types(self):
        print("\n===== Data Types =====")
        print(self.df.dtypes)

    def missing_values(self):
        print("\n===== Missing Values =====")
        print(self.df.isnull().sum())

    def duplicate_records(self):
        print("\n===== Duplicate Records =====")
        print("Duplicate Rows :", self.df.duplicated().sum())

    def descriptive_statistics(self):
        print("\n===== Descriptive Statistics =====")
        print(self.df.describe())

    def memory_usage(self):
        print("\n===== Memory Usage =====")
        print(self.df.memory_usage(deep=True))

    def summary_information(self):
        print("\n===== Dataset Information =====")
        self.df.info()

    def inspect_dataset(self):
        """Run all inspection methods"""
        self.first_five_records()
        self.last_five_records()
        self.dataset_shape()
        self.column_names()
        self.data_types()
        self.missing_values()
        self.duplicate_records()
        self.descriptive_statistics()
        self.memory_usage()
        self.summary_information()