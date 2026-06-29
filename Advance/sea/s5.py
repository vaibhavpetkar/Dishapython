import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset('tips')

# Box plot grouped by day, split by gender
sns.boxplot(data=tips, x='day', y='total_bill', hue='sex', palette='pastel')

plt.title('Total Bill Distribution by Day and Gender')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

