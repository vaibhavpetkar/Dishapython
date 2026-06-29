import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset('tips')

# Bar plot: average total bill for each day
sns.barplot(data=tips, x='day', y='total_bill', palette='viridis', errorbar=None)

plt.title('Average Total Bill by Day')
plt.xlabel('Day of Week')
plt.ylabel('Average Total Bill ($)')
plt.show()
