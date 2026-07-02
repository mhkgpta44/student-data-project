# Student Performance Data Handling and Analysis System

## Project Overview

This project is developed using **Python** and the **Pandas** library. It performs complete data handling operations on a student dataset, including loading, cleaning, transformation, analysis, filtering, sorting, grouping, statistical analysis, and report generation.

---

## Project Structure

```
Student_Data_Project/
│
├── data/
│   └── student_dataset_v2.csv
│
├── output/
│   ├── cleaned_data.csv
│   ├── toppers.csv
│   ├── failed_students.csv
│   ├── grade_distribution.csv
│   └── report.csv
│
├── src/
│   ├── load_data.py
│   ├── clean_data.py
│   ├── transform.py
│   ├── analyze.py
│   └── report.py
│
├── main.py
└── README.md
```

---

## Modules

### Module 1
- Load CSV dataset
- Display first five records
- Display last five records
- Display dataset shape
- Display column names
- Display data types

### Module 2
- Missing value detection
- Duplicate record detection
- Descriptive statistics
- Memory usage
- Dataset information

### Module 3
- Remove duplicate records
- Handle missing values
- Validate Attendance
- Validate Study Hours
- Validate Marks
- Export cleaned dataset

### Module 4
- Grade Generation
- Result Generation
- Performance Score Calculation

### Module 5
- Top Performing Students
- Failed Students
- Students with Attendance below 75%
- Students studying more than 8 hours

### Module 6
- Average Marks
- Highest Marks
- Lowest Marks
- Average Attendance
- Average Study Hours
- Pass Percentage
- Fail Percentage
- Grade Distribution

### Module 7
- Sorting by Marks
- Sorting by Attendance
- Sorting by Study Hours

### Module 8
- Average Marks by Grade
- Student Count by Grade
- Average Attendance by Grade

### Module 9
- Mean
- Median
- Mode
- Standard Deviation
- Variance
- Correlation Matrix

### Module 10
Generate:
- report.csv
- grade_distribution.csv

---

## Requirements

Install Pandas:

```bash
pip install pandas
```

---

## Run Project

```bash
python main.py
```

---

## Output Files

The project automatically creates:

- cleaned_data.csv
- toppers.csv
- failed_students.csv
- grade_distribution.csv
- report.csv

inside the **output/** folder.

---

## Technologies Used

- Python 3.x
- Pandas

---

## Author

Student Performance Data Handling and Analysis System