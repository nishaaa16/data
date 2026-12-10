import pandas as pd

# Create a sample dataset
data = {
    "Name": ["Nisha", "Priya", "Ram", "Kavi", "Arun"],
    "Age": [21, 22, 20, 21, 23],
    "Marks": [85, 90, 78, 88, 95]
}

df = pd.DataFrame(data)

# 1. First five rows
print("First Five Rows:")
print(df.head())

# Dataset shape
print("Shape:", df.shape)

# 2. Column names and data types
print("Column Names:", df.columns)
print(df.info())

# 3. Missing values
print("Missing Values:")
print(df.isnull().sum())

# Duplicate rows
print("Duplicates:", df.duplicated().sum())

# 4. Descriptive statistics
print("Statistics:")
print(df.describe())