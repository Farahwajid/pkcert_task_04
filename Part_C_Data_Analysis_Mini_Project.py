import pandas as pd

# 1. Read the dataset
try:
    df = pd.read_csv('data/titanic.csv')
    print("--- Dataset Loaded Successfully ---")
except FileNotFoundError:
    print("Error: Please make sure 'titanic.csv' is saved inside the 'data' folder.")
    exit()

# 2. Check for missing values before cleaning
print("\n--- Missing Values Before Cleaning ---")
print(df.isnull().sum())

# 3. Clean missing values
if 'Age' in df.columns:
    df['Age'] = df['Age'].fillna(df['Age'].median())

if 'Embarked' in df.columns:
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

if 'Cabin' in df.columns:
    df = df.drop(columns=['Cabin'])

print("\n--- Missing Values After Cleaning ---")
print(df.isnull().sum())

# 4. Generate Summary Statistics
print("\n--- Summary Statistics ---")
print(df.describe())

# 5. Perform Basic Exploratory Data Analysis (EDA)
print("\n--- Key Explanatory Findings ---")
if 'Survived' in df.columns and 'Sex' in df.columns:
    print("Survival Rate by Gender:\n", df.groupby('Sex')['Survived'].mean())

if 'Survived' in df.columns and 'Pclass' in df.columns:
    print("\nSurvival Rate by Passenger Class:\n", df.groupby('Pclass')['Survived'].mean())