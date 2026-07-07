import pandas as pd

# =====================================================================
# Q1: Create and manipulate Pandas Series and DataFrames
# =====================================================================
print("--- Question 1: Series and DataFrame Creation ---")
prices_series = pd.Series([100, 250, 400], index=['Item_A', 'Item_B', 'Item_C'])

data_dict = {
    'Employee': ['Ahmed', 'Fatima', 'Zain', 'Sana', 'Ali'],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'HR'],
    'Salary': [85000, 60000, 90000, 75000, 55000]
}
df = pd.DataFrame(data_dict)

print("Pandas Series:\n", prices_series)
print("\nPandas DataFrame:\n", df)


# =====================================================================
# Q2: Perform indexing, filtering, sorting, and selection operations
# =====================================================================
print("\n--- Question 2: Filtering, Sorting, and Selection ---")
name_salary_df = df[['Employee', 'Salary']]
it_filter = df[df['Department'] == 'IT']
sorted_df = df.sort_values(by='Salary', ascending=False)

print("Selected Columns:\n", name_salary_df)
print("\nFiltered (IT Department):\n", it_filter)
print("\nSorted Data:\n", sorted_df)


# =====================================================================
# Q3: Apply groupby operations to summarize datasets
# =====================================================================
print("\n--- Question 3: Groupby Aggregation ---")
dept_summary = df.groupby('Department')['Salary'].mean().reset_index()
print("Average Salary by Department:\n", dept_summary)


# =====================================================================
# Q4: Merge and join multiple DataFrames and explain the results
# =====================================================================
print("\n--- Question 4: Merging DataFrames ---")
dept_locations = pd.DataFrame({
    'Department': ['IT', 'HR', 'Finance'],
    'Location': ['Building A', 'Building B', 'Building C']
})

merged_dataframe = pd.merge(df, dept_locations, on='Department', how='inner')
print("Merged DataFrame:\n", merged_dataframe)

"""
EXPLANATION OF RESULTS:
The merge operation acts like a relational Inner Join. It matches the 'Department' values 
from both data sets and maps the correct location information onto each specific employee record.
"""