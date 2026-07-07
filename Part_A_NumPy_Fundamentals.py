import numpy as np
import time

# =====================================================================
# Q1: Create one-dimensional and multi-dimensional NumPy arrays
# =====================================================================
print("--- Question 1: Array Creation ---")
arr_1d = np.array([1, 2, 3, 4, 5, 6])
arr_2d = np.arange(12).reshape(3, 4)
zeros_matrix = np.zeros((2, 3))

print("1D Array:", arr_1d)
print("2D Array:\n", arr_2d)
print("Zeros Matrix:\n", zeros_matrix)


# =====================================================================
# Q2: Perform array indexing, slicing, reshaping, and math operations
# =====================================================================
print("\n--- Question 2: Indexing, Slicing, Reshaping & Math ---")
print("Element at row 1, column 2:", arr_2d[1, 2])
print("Sliced Sub-array (First 2 rows, cols 1-2):\n", arr_2d[:2, 1:3])

reshaped_arr = arr_1d.reshape(2, 3)
print("Reshaped Array (2x3):\n", reshaped_arr)
print("Array multiplied by 2:", arr_1d * 2)


# =====================================================================
# Q3: Demonstrate broadcasting using practical examples & advantages
# =====================================================================
print("\n--- Question 3: Broadcasting ---")
matrix = np.array([[10, 20, 30], [40, 50, 60]])
row_vector = np.array([1, 2, 3])

broadcasted_result = matrix + row_vector
print("Broadcasting Result (Matrix + Row Vector):\n", broadcasted_result)

"""
ADVANTAGES OF BROADCASTING:
1. Memory Efficiency: It avoids duplicating data. The smaller array is virtually 
   stretched to match the larger array without copying data into memory blocks.
2. Computational Speed: Operations run in optimized, compiled C code under the hood.
"""


# =====================================================================
# Q4: Implement vectorized operations and compare them with loops
# =====================================================================
print("\n--- Question 4: Vectorization vs Loops ---")
large_arr = np.arange(1_000_000)

# Loop Approach
start_time = time.time()
loop_result = [x + 5 for x in large_arr]
loop_duration = time.time() - start_time

# Vectorized Approach
start_time = time.time()
vector_result = large_arr + 5
vector_duration = time.time() - start_time

print(f"Traditional Loop Time: {loop_duration:.5f} seconds")
print(f"Vectorized Operation Time: {vector_duration:.5f} seconds")


# =====================================================================
# Q5: Perform linear algebra operations
# =====================================================================
print("\n--- Question 5: Linear Algebra ---")
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

mat_mul = np.dot(A, B)
A_transpose = A.T
A_inverse = np.linalg.inv(A)

print("Matrix Multiplication (A . B):\n", mat_mul)
print("Transpose of A:\n", A_transpose)
print("Inverse of A:\n", A_inverse)