import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset('tips')

# Histogram with KDE (smooth curve)
sns.histplot(data=tips, x='total_bill', bins=20, kde=True, color='steelblue')

plt.title('Distribution of Total Bill Amounts')
plt.xlabel('Total Bill ($)')
plt.ylabel('Count (number of people)')
plt.show()
