# Name: Sahil Raj
# Roll Number: 11250
# Unit: 5
# Question Number: 5.2

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parent

def main():
    data = {
        "Student": [f"Student_{i:02d}" for i in range(1, 21)],
        "Python": [78, 88, 92, 65, 74, 81, 90, 56, 69, 85, 77, 94, 62, 71, 83, 59, 96, 68, 80, 73],
        "Java":   [72, 84, 95, 60, 79, 86, 88, 58, 71, 82, 75, 91, 64, 70, 89, 55, 93, 67, 78, 76],
        "DBMS":   [80, 90, 89, 68, 75, 84, 92, 61, 70, 87, 79, 96, 66, 73, 85, 57, 94, 72, 82, 77],
        "Networks":[76, 86, 91, 63, 72, 88, 94, 54, 68, 84, 80, 93, 60, 75, 87, 58, 97, 69, 81, 74],
        "Maths":  [81, 89, 94, 67, 77, 83, 90, 59, 73, 86, 78, 95, 65, 72, 88, 56, 92, 70, 84, 79],
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Java", "DBMS", "Networks", "Maths"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

    def grade(value):
        if value >= 90: return "A"
        if value >= 80: return "B"
        if value >= 70: return "C"
        if value >= 60: return "D"
        return "F"

    df["Grade"] = df["Percentage"].apply(grade)
    averages = df[subjects].mean()
    print("--- STUDENT PERFORMANCE ---")
    print(df.to_string(index=False))
    print("\nSubject averages:")
    print(averages.round(2))
    print("\nGrade distribution:")
    print(df["Grade"].value_counts().sort_index())

    # (a) Bar chart: average marks per subject.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f")
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "subject_average_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart: grade distribution with the largest slice exploded.
    grade_counts = df["Grade"].value_counts().sort_index()
    explode = [0.10 if count == grade_counts.max() else 0 for count in grade_counts.values]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Student Grade Distribution")
    ax.legend(title="Grades")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram: overall percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "overall_percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved three high-DPI PNG charts in Unit_5.")

if __name__ == "__main__":
    main()
