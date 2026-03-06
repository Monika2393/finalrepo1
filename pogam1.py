matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Display the matrix
print("Matrix:")
for row in matrix:
    print(row)

# Calculate and print row-wise sum
print("\nRow-wise Sum:")
for i in range(3):
    row_sum = 0
    for j in range(3):
        row_sum += matrix[i][j]
    print(f"Sum of Row {i+1}: {row_sum}")

# Calculate and print column-wise sum
print("\nColumn-wise Sum:")
for j in range(3):
    col_sum = 0
    for i in range(3):
        col_sum += matrix[i][j]
    print(f"Sum of Column {j+1}: {col_sum}")
    print(f"Sum of Column {j+1}: {col_sum}")

