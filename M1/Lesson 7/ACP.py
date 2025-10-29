# Program to check the ASCII code of different alphabets using operators

char = input("Enter a character: ")

# Get ASCII value
ascii_value = ord(char)

# Using membership operator to check if character is an alphabet
if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz":
    print("The ASCII code of", char, "is:", ascii_value)

    # Using identity operator to check uppercase or lowercase
    if char.isupper() is True:
        print("It is an uppercase alphabet.")
    elif char.islower() is True:
        print("It is a lowercase alphabet.")

    # Using bitwise operator to demonstrate bit operations on ASCII
    print("After performing bitwise AND with 1:", ascii_value & 1)
else:
    print("The entered character is not an alphabet.")
