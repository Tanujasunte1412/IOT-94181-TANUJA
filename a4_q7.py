# Matrix 1: list of lists (3x4)
matrix1 = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

# Matrix 2: tuple of tuples (3x4)
matrix2 = (
    (12, 11, 10, 9),
    (8, 7, 6, 5),
    (4, 3, 2, 1)
)

# Function to add and subtract matrices
def matrix_operations(m1, m2):
    addition = []
    subtraction = []

    for i in range(len(m1)):
        add_row = []
        sub_row = []
        for j in range(len(m1[0])):
            add_row.append(m1[i][j] + m2[i][j])
            sub_row.append(m1[i][j] - m2[i][j])
        addition.append(add_row)
        subtraction.append(sub_row)

    return addition, subtraction

# Main
add_result, sub_result = matrix_operations(matrix1, matrix2)

print("Addition Result:")
for row in add_result:
    print(row)

print("\nSubtraction Result:")
for row in sub_result:
    print(row)