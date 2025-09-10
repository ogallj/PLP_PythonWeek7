# Task: Data Analysis and Visualization on Iris Dataset

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# Task 1: Load and Explore the Dataset
# ---------------------------

try:
    # Load the dataset (replace 'iris.csv' with your CSV file path if needed)
    df = pd.read_csv('iris.csv')
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    print("Error: The CSV file was not found.")
    exit()
except pd.errors.ParserError:
    print("Error: Could not parse the CSV file.")
    exit()

# Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head(), "\n")

# Check data types and missing values
print("Dataset info:")
print(df.info(), "\n")

print("Missing values in each column:")
print(df.isnull().sum(), "\n")

# Handle missing values (drop rows with missing values)
df.dropna(inplace=True)
print("Dataset after dropping missing values:")
print(df.isnull().sum(), "\n")

# ---------------------------
# Task 2: Basic Data Analysis
# ---------------------------

# Summary statistics
print("Basic statistics for numerical columns:")
print(df.describe(), "\n")

# Grouping by species and computing mean of numerical columns
if 'species' in df.columns:
    group_mean = df.groupby('species').mean()
    print("Mean values grouped by species:")
    print(group_mean, "\n")

# ---------------------------
# Task 3: Data Visualization
# ---------------------------

# Set seaborn style
sns.set(style="whitegrid")

# 1️⃣ Line chart: Example using cumulative sepal length
plt.figure(figsize=(8, 5))
df['cumulative_sepal_length'] = df['sepal_length'].cumsum()
plt.plot(df.index, df['cumulative_sepal_length'], marker='o', color='blue')
plt.title("Cumulative Sepal Length")
plt.xlabel("Index")
plt.ylabel("Cumulative Sepal Length")
plt.show()

# 2️⃣ Bar chart: Average petal length per species
plt.figure(figsize=(8, 5))
sns.barplot(x='species', y='petal_length', data=df)
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length")
plt.show()

# 3️⃣ Histogram: Distribution of sepal width
plt.figure(figsize=(8, 5))
plt.hist(df['sepal_width'], bins=10, color='green', edgecolor='black')
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width")
plt.ylabel("Frequency")
plt.show()

# 4️⃣ Scatter plot: Sepal length vs Petal length
plt.figure(figsize=(8, 5))
sns.scatterplot(x='sepal_length', y='petal_length', hue='species', data=df, palette='Set2')
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.legend(title='Species')
plt.show()

print("Data analysis and visualization completed successfully!")
