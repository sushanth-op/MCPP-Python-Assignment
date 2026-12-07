# Q2: Nested-Loop Program:
# This program prints multiplication tables from 1 to 10 in a grid.
# The outer loop selects the number and the inner loop prints its table.

print("MULTIPLICATION TABLES FROM 1 TO 10")
print()

for number in range(1, 11):
    for multiplier in range(1, 11):
        print(f"{number * multiplier:4}", end="")
    print()  # Move to the next row after each table
