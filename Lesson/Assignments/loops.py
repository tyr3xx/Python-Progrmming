#multiplication table

for i in range(1, 12):
    for j in range(1, 12):
        print(f"{i * j:5}", end="")
    print()

#Summ of a row of numbers in  a matrix

# matrix = [
#  [1, 2, 3],
#  [3, 7, 8],
#  [2, 7 ,6]
#  ]
# for row in matrix:
#       row_sum = 0
#       for item in row:
#             row_sum += item
#       print(f"Sum of {row} is {row_sum})

#pyramid pattern

# n = 5
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * (2 * i - 1))
