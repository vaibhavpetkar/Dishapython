import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset('tips')

# Scatter plot with multiple visual groupings
sns.scatterplot(data=tips,
                x='total_bill',  # horizontal axis
                y='tip',         # vertical axis
                hue='sex',       # color by gender
                style='smoker',  # dot shape by smoking status
                size='size',     # dot size by party size
                palette='Set1')

plt.title('Tips vs Total Bill')
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip ($)')
plt.show()
