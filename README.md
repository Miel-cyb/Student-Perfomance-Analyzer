Student Performance Analyzer
Overview

A lightweight Python tool that reads student records from an Excel file, analyzes academic performance using Pandas and NumPy, identifies early signs of underperformance, and performs correlation analysis (e.g., between attendance and final grades). The script produces visualizations and saves an analyzed report as an Excel file.

Key Features

Load student data from an Excel file (student_data.xlsx)

Compute basic statistics and detect underperforming students

Add a Performance_Level column (Good / Average / Poor)

Flag early warnings (based on attendance and test score)

Compute and visualize correlation matrix (attendance, test score, assignments, final grade)

Export a full analyzed report to Excel (student_performance_report.xlsx)

Requirements

Python 3.8+ (you used Python 3.13)

Libraries:

pandas

numpy

matplotlib

seaborn

openpyxl

Quick Start

Place student_data.xlsx in the same folder as studentAnalyzer.py.

Run the analyzer:

python studentAnalyzer.py


Expected output:

Console prints (data head, basic stats, underperforming list, correlation matrix)

A visualization window showing the correlation heatmap

student_performance_report.xlsx saved in the same folder

Usage Notes & Tips

Column names must match exactly. Example expected columns:
Student_ID, Name, Attendance (%), Test_Score, Assignment_Score, Final_Grade
