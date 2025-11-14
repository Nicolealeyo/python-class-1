age = int(input("Enter your age: "))

if age >= 18:
    print("You are qualified to be a voter")

else:
    print("You are not qualified to be a voter")  

    print()  

    #A simple program to check the largest number amongst three numbers

first = int (input("Enter first number:"))
second = int (input("Enter second number:"))
third = int (input("Enter third number:"))   

if first > second and first > third:
    print(first, "is the largest number")

elif second > first and second > third:
     print(second, "is the largest number") 

else :
    print(third, "is the largest number")     
