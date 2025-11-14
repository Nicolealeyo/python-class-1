#Parent class/super class/Base class
class Animal:
    isMammal = True

    def movement(self):
        print("Animal is moving")
#child class/sub class/derived class
class Duck(Animal):
    hasFeathers = True

    def swim(self):
        print("duck is swimming")

    def sound(self):
        print("Quacks!!!")

class Cat(Duck):
    def meow(self):
        print("Meow!!  Meow!!  Meow!!")

#Creating objects
a = Animal()

d = Duck()
d.movement()
print(d.hasFeathers)

c = Cat()
