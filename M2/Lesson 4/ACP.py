# Program to convert a decimal number to a binary number

# Ask the user to enter a decimal number
decimal = int(input("Enter a decimal number: "))

binary = ""  # empty string to store binary result
num = decimal  # keep a copy of the original number

# Use a while loop to perform conversion
while num > 0:
    remainder = num % 2
    binary = str(remainder) + binary  # add remainder in front
    num = num // 2  # divide the number by 2

# If user enters 0
if binary == "":
    binary = "0"

print(f"The binary equivalent of {decimal} is {binary}.")
