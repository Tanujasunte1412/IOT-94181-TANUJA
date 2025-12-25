# Input tuple of tuples
data = (
    (10, 10, 10, 12),
    (30, 45, 56, 45),
    (81, 80, 39, 32),
    (1, 2, 3, 4)
)

# Calculate column-wise averages
averages = []
num_rows = len(data)
num_cols = len(data[0])

for col in range(num_cols):
    col_sum = 0
    for row in range(num_rows):
        col_sum += data[row][col]
    averages.append(col_sum / num_rows)

print(" ")
print("Output:", averages)
print(" ")