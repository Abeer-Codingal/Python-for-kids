# Program to swap 3 values

# Input values
a = int(input("Enter first value (a): "))
b = int(input("Enter second value (b): "))
c = int(input("Enter third value (c): "))

print("\nBefore swapping:")
print("a =", a, "b =", b, "c =", c)

# Swapping logic
# Let’s rotate values: a → b, b → c, c → a
a, b, c = c, a, b

print("\nAfter swapping:")
print("a =", a, "b =", b, "c =", c)
