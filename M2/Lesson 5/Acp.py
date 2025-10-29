# Program to print a mirrored right-angled triangle pattern

# Ask the user to enter the number of rows
rows = int(input("Enter number of rows: "))

# Loop through each row
for i in range(1, rows + 1):
    # Print spaces first, then stars
    print(" " * (rows - i) + "*" * i)
