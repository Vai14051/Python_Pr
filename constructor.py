class Employee:
    company="asus"
    def __init__(self, salary, name, bond):
        self.salary = salary
        self.name = name
        self.bond = bond
        
    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"The name of the employee is {self.name} and salary is {self.salary} and {self.bond}")
e1 = Employee(34000,"John Doe", 4)
print(e1.company) ; #will always print instance attribute whenever present
e1.get_info(); #This will always print he class attribute 

# Object interpection
print(dir(e1));