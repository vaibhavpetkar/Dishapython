import seaborn as sns
import matplotlib.pyplot as plt

# Load the flights dataset
flights = sns.load_dataset('flights')

# Filter only first 4 years for clarity
data = flights.query('year <= 1952')

# Draw the line plot
sns.lineplot(data=data, x='month', y='passengers',
             hue='year', palette='tab10', marker='o')

# Add title and labels
plt.title('Monthly Passengers (1949-1952)')
plt.xlabel('Month')
plt.ylabel('Number of Passengers')

# Display the chart
plt.show()

