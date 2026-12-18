
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
# Student dataset

# Step 1: Load Dataset

file_path = Path(__file__).parent / "students.csv"
df = pd.read_csv(file_path)

# Step 2: Data Inspection

print("\n--- Dataset Information ---")
df.info()

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())

print("\n--- Department Count ---")
print(df["Department"].value_counts())


# Step 3: Data Cleaning

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df.duplicated().sum())

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nAfter Filling Missing Values:")
print(df.isnull().sum())

print("\n--- Cleaned Dataset ---")
print(df)

print("\nTotal Rows After Cleaning:", len(df))

# Step 4: Sort Students by Marks

df_sorted = df.sort_values(by="Marks", ascending=False)

print("\n--- Students Ranked by Marks ---")
print(df_sorted[["Name", "Marks"]])

# Step 5: Filter Students

high_scorers = df[df["Marks"] > 80]

print("\n--- Students Scoring Above 80 ---")
print(high_scorers[["Name", "Marks"]])

# Step 6: Multiple Conditions

top_performers = df[
    (df["Marks"] > 80) &
    (df["Attendance"] > 85)
]

print("\n--- Top Performing Students ---")
print(top_performers[["Name", "Marks", "Attendance"]])

# Step 7: OR Filtering

or_students = df[
    (df["Marks"] > 90) |
    (df["Attendance"] > 90)
]

print("\n--- Students Matching Either Condition ---")
print(or_students[["Name", "Marks", "Attendance"]])

# Step 8: Department Filtering

it_students = df[df["Department"] == "IT"]

print("\n--- IT Department Students ---")
print(it_students[["Name", "Department", "Marks"]])

# Step 9: GroupBy Department

department_average = df.groupby("Department")["Marks"].mean()

print("\n--- Department-wise Average Marks ---")
print(department_average)

# Step 10: Multiple GroupBy Calculations

department_stats = df.groupby("Department")["Marks"].agg(
    ["mean", "max", "min"]
)

print("\n--- Department Performance Statistics ---")
print(department_stats)

# Step 11: Value Counts

department_counts = df["Department"].value_counts()

print("\n--- Department Student Count ---")
print(department_counts)

# Step 12: Apply Function

def performance(marks):
    if marks >= 85:
        return "Excellent"
    elif marks >= 70:
        return "Good"
    else:
        return "Needs Improvement"

df["Performance"] = df["Marks"].apply(performance)

print("\n--- Student Performance Category ---")
print(df[["Name", "Marks", "Performance"]])

# Step 13: Map Function

department_names = {
    "IT": "Information Technology",
    "CSE": "Computer Science",
    "AIDS": "Artificial Intelligence"
}

df["Department_Name"] = df["Department"].map(department_names)

print("\n--- Department Full Names ---")
print(df[["Name", "Department", "Department_Name"]])

# Step 4: Data Type Validation

print("\n--- Data Types Before Conversion ---")
print(df.dtypes)

df["StudyHours"] = df["StudyHours"].astype(int)
df["Attendance"] = df["Attendance"].astype(int)
df["Marks"] = df["Marks"].astype(int)

print("\n--- Data Types After Conversion ---")
print(df.dtypes)
# Department Performance Summary
department_pivot = df.pivot_table(
    index="Department",
    values=["Marks", "Attendance", "StudyHours"],
    aggfunc="mean"
)

print("\n--- Department Performance Summary ---")
print(department_pivot)


# Step 5: Student Performance Analysis

print("\n--- Student Performance Analysis ---")

print("Average Marks:", df["Marks"].mean())

print("Highest Marks:", df["Marks"].max())

print("Lowest Marks:", df["Marks"].min())

print("Top Student:")
print(df.loc[df["Marks"].idxmax()])

print("\nDepartment-wise Average Marks:")
print(df.groupby("Department")["Marks"].mean())

# Step 6: Student Marks Visualization

plt.figure(figsize=(10, 5))

plt.bar(df["Name"], df["Marks"])

plt.title("Student Marks Comparison")
plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.show()

# Step 7: Study Hours vs Marks

plt.figure(figsize=(8, 5))

plt.scatter(df["StudyHours"], df["Marks"])

plt.title("Study Hours vs Student Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()

# Step 8: Department-wise Performance

dept_marks = df.groupby("Department")["Marks"].mean()

plt.figure(figsize=(8, 5))

plt.bar(dept_marks.index, dept_marks.values)

plt.title("Department-wise Average Marks")
plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.show()

# Step 9: Department-wise Attendance

dept_attendance = df.groupby("Department")["Attendance"].mean()

print("\n--- Department-wise Average Attendance ---")
print(dept_attendance)

plt.figure(figsize=(8, 5))

plt.bar(dept_attendance.index, dept_attendance.values)

plt.title("Department-wise Average Attendance")
plt.xlabel("Department")
plt.ylabel("Average Attendance (%)")

plt.show()


# Step 10: Correlation Analysis

print("\n--- Correlation Analysis ---")

correlation = df[["StudyHours", "Attendance", "Marks"]].corr()

print(correlation)

plt.figure(figsize=(7, 5))

plt.imshow(correlation, cmap="coolwarm")

plt.colorbar()

plt.xticks(range(3), correlation.columns)
plt.yticks(range(3), correlation.columns)

plt.title("Student Performance Correlation")

plt.show()


# Step 11: Final Project Insights

print("\n========== PROJECT INSIGHTS ==========")

print("Total Students:", len(df))

print("Average Marks:", round(df["Marks"].mean(), 2))

print("Average Attendance:", round(df["Attendance"].mean(), 2))

print("Top Student:", df.loc[df["Marks"].idxmax(), "Name"])

print("Best Department:",
    df.groupby("Department")["Marks"].mean().idxmax())

print("Lowest Performing Student:",
    df.loc[df["Marks"].idxmin(), "Name"])

print("======================================")





























































































