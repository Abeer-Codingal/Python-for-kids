# Program to count the number of digits in a number

# Ask the user to enter a number
num = int(input("Enter a number: "))

count = 0  # variable to store digit count
temp = num  # store the original number for display

# Use a while loop to count digits
while num != 0:
    num = num // 10  # remove the last digit
    count += 1       # increase digit count by 1

print(f"The number {temp} has {count} digits.")
