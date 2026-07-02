from load_data import DataLoader
from clean_data import DataCleaner
from transform import DataTransformer
from analyze import DataAnalyzer
from report import ReportGenerator


def main():

    file_path = "student_dataset_v2.csv"

    # -----------------------------
    # Module 1 & 2
    # -----------------------------
    loader = DataLoader(file_path)

    df = loader.load_data()

    if df is None:
        print("Dataset could not be loaded.")
        return

    loader.inspect_dataset()

    # -----------------------------
    # Module 3
    # -----------------------------
    cleaner = DataCleaner(df)

    cleaned_df = cleaner.clean_dataset()

    # -----------------------------
    # Module 4
    # -----------------------------
    transformer = DataTransformer(cleaned_df)

    transformed_df = transformer.transform_data()

    # -----------------------------
    # Module 5 to 9
    # -----------------------------
    analyzer = DataAnalyzer(transformed_df)

    analyzer.analyze()

    # -----------------------------
    # Module 10
    # -----------------------------
    report = ReportGenerator(transformed_df)

    report.generate_report()

    print("\n===================================")
    print("PROJECT COMPLETED SUCCESSFULLY")
    print("===================================")


if __name__ == "__main__":
    main()