import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
tips = sns.load_dataset("tips")
print(tips.head())

# Average total bill by day and time
avg_total_bill = tips.groupby(['day', 'time'])['total_bill'].mean().reset_index()
print("Average Total Bill by Day and Time:")
print(avg_total_bill)

# Maximum tip amount by smoker status
max_tip = tips.groupby(['smoker'])['tip'].max().reset_index()
print("\nMaximum Tip Amount by Smoker Status:")
print(max_tip)

# Visualization
plt.figure(figsize=(8, 5))
sns.barplot(data=avg_total_bill, x='day', y='total_bill', hue='time')
plt.title('Average Total Bill by Day and Time')
plt.xlabel('Day of the Week')
plt.ylabel('Average Total Bill ($)')
plt.show()