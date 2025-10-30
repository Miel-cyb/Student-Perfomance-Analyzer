import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt



data = pd.read_excel('student_data.xlsx')
print('Loaded')
print(data.head())

print('Statistics')
print(data.describe())

underperforming = data[data['Final_Grade'] < 50]
print("Underperforming Students")
print(underperforming[['Name', 'Final_Grade']])

data['Performance_level'] = np.where(data['Final_Grade'] >= 70, 'Excellent',
                            np.where(data['Final_Grade'] >=60, 'Good',
                            np.where(data['Final_Grade'] >=50, 'Average', 'Poor'
                                     )        
                                     ))

# Performance Level 
print('Performance all students')
print(data[['Name', 'Final_Grade', 'Performance_level']])

correlation = data[['Attendance (%)','Test_Score', 'Assignment_Score', 'Final_Grade']].corr()
print('Correlation Analysis')
print(correlation)

# Visualizing results
plt.figure(figsize=(8,6))
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation between attendance and performance')
plt.show()

data['Early Warning'] =  np.where((data['Attendance (%)'] < 60) | (data['Test_Score']  < 50), 'At Risk', 'Safe')
print('Students with early warning signs of underperformance')
print(data[['Name', 'Attendance (%)', 'Test_Score', 'Early Warning']])

data.to_excel('student_data', index=False)
print('Successfully save to workbook')