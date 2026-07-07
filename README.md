# PKCERT Task 04: NumPy & Pandas for Data Analysis

## Project Structure
- `Part_A_NumPy_Fundamentals.py`: Code covering array creation, slicing, vectorization benchmarking, and linear algebra.
- `Part_B_Pandas_Fundamentals.py`: Code covering data manipulation, filtering, custom groupby groupings, and merging operations.
- `Part_C_Data_Analysis_Mini_Project.py`: Comprehensive Python script for handling missing data values and performing EDA.
- `data/titanic.csv`: The target dataset source file.

## Dataset Description
- **Dataset Chosen**: Titanic Passenger Dataset (CSV)
- **Features Analyzed**: Passenger Class (Pclass), Sex, Age, and Survival Status.

## Data Cleaning Process
- Checked for null entries using `.isnull().sum()`.
- Imputed missing fields in the `Age` variable dynamically with its median calculation.
- Cleaned missing categorical gaps in `Embarked` using its most frequent statistical mode.
- Safely excluded the heavily broken `Cabin` column block to maximize data structure consistency.

## Key Findings & Explanatory Insights
1. **Gender Skew**: Female passengers preserved a remarkably higher survival trend rate over male passengers.
2. **Economic Class Impact**: Upper-class passengers (`Pclass = 1`) had a substantial survival advantage compared to lower-tier third-class passengers.