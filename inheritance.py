class Animal:  # Parent class (superclass)
    location = "Australia"   
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Generic animal sound.........")

class Dog(Animal):  # Dog inherits from Animal (Dog is a subclass of Animal)
    def speak(self):  # We *override* the speak method (more on this later)
        print("Woof!")
        super().speak()  # we called the method of parent class

d= Dog("Bruno")
d.speak()
print(d.location)