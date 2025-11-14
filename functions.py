#function is also called a method-block of code that perform a task.

# 1. Standard Library functions/Inbuilt Functions - Already exists

y = max(45, 89, 67, 50)
print("The maximum value is", y)

x = min(78, 60, 40)
print("The minimum value is", x)

# 2. User-defined functions-Created and defined by the user

def greeting():
    print("Hello World!!")
greeting() # calling a function

#parameters and arguments
def add(num1, num2):
    print(num1 + num2)
add(34 ,56)
add(12 , 89)

print()

def student(name, age, course, gender):
    print(name, age, course, gender)
student("Nicole", 23, "Ethical Hacking", "Female")
student("Sammy", 26, "Web Development", "Male")

