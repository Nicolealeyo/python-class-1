class Dog:

    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age

dog1 = Dog("Chester", "German Shepherd", 3)
print(dog1.name, dog1.breed, dog1.age)

dog2 = Dog("Zulu", "Bourbel", 8)
print(dog2.name, dog2.breed, dog2.age)

dog3 = Dog("Lulu","Siberian Husky", 4)
print(dog3.name, dog3.breed, dog3.age)
