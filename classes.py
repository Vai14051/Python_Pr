#Classes and Objects: The Blueprint and the Building
#Class: Think of a class as a blueprint or a template. It defines what an object will be like – what data it will hold and what actions it can perform. It doesn't create the object itself, just the instructions for creating it. It's like an architectural plan for a house.

#Object (Instance): An object is a specific instance created from the class blueprint. If "Car" is the class, then your red Honda Civic is an object (an instance) of the "Car" class. Each object has its own unique set of data. It's like the actual house built from the architectural plan.

#Let's see this in Python:

class Employee:
    company ="Hp"
    def get_salary(self):
        if(self == "e2"):
            return 35000
        else:
            return 5123656
    
    # these are the instances of the class 
    
e =Employee()
print(e.get_salary())
e2 =Employee()
print(e2.get_salary(), "This is e2 object ")
print(e.company)