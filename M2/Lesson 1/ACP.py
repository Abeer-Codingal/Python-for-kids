# Program to allow only students aged between 10 and 20 years

# Taking input for student's age
age = int(input("Enter the student's age: "))

# Checking the age condition
if age >= 10 and age <= 20:
    print("✅ The student is allowed to enroll in the class.")
else:
    print("❌ The student is NOT allowed to enroll in the class.")
