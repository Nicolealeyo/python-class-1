# Example: Encapsulation in a Farm Management System

class Worker:
    def __init__(self, name, salary):
        self.name = name          # public attribute
        self.__salary = salary    # private attribute (encapsulated)

    # Getter method to access private salary
    def get_salary(self):
        return self.__salary

    # Setter method to update private salary
    def set_salary(self, amount):
        if amount > 0:
            self.__salary = amount
        else:
            print("Salary must be positive!")

# Create a Worker object
worker1 = Worker("John", 500)

# Access public attribute directly
print("Worker Name:", worker1.name)

# Access private attribute via getter
print("Worker Salary:", worker1.get_salary())

# Update salary using setter
worker1.set_salary(600)
print("Updated Salary:", worker1.get_salary())

# Attempt to access private attribute directly (will fail)
# print(worker1.__salary)   # Uncommenting this line will raise an AttributeError
