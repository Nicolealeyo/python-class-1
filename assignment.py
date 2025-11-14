# Program to check if a number is even or odd


number = int(input("Enter a number: "))

if number == 0:
    print(number, "is neutral.")

elif number%2 == 0:
    print(number, "is even")
else:
    print(number, "is odd number")

