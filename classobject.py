#class - is a blueprint of an object
#object- is an instance of a class

class Employee:
    #Attributes/characteristics/variables
    name = "Jane"
    position = "HR"
    gender = "Female"
    Salary = "56000" 
    

    #Behaviour/Method/Function
    def movement(self):
        print("Employee is walking")

    def work(self):
        print("Employee is working")

employee1 = Employee() #Creating an object/Instance of a class
print("Employee1 is a", employee1.gender)

employee2 = Employee()
print(employee2.Salary)

employee3 = Employee()
print(employee3.position)

