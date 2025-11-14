import first_task as sns
import matplotlib.pyplot as plt
penguins = sns.load_dataset("penguins")
print(penguins.head())
numeric_data = penguins.select_dtypes(include='number')
corr_matrix = numeric_data.corr()
print("Correlation Matrix:")
print(corr_matrix)
plt.figure(figsize=(8,6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap - Penguins Dataset")
plt.show()