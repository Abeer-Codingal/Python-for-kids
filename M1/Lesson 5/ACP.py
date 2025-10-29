# Program to suggest wearing light clothes based on temperature

# Take input from the user
temperature = float(input("Enter the current temperature in °C: "))

# Decision based on temperature
if temperature >= 25:
    print("It's warm! You can wear light and soft clothes.")
elif 15 <= temperature < 25:
    print("It's a bit cool. You might want to wear something light but with a layer.")
else:
    print("It's cold! Better wear a jacket or pullover to stay warm.")
