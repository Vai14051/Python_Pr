class Employee:
    company = "Asus"
    # this is class attribute 
    
    
    def __init__(self, salary, name, bond,company):
        self.salary = salary
        self.name = name
        self.bond = bond
        self.company = company
        
    def get_salary(self):
        return self.salary
    
    def get_info(self):
        print(f"The name of the employee is {self.name} and salary is {self.salary} and {self.bond} and {self.company}")
e1 = Employee(34000,"John Doe", 4,"Tesla")
e1.get_info();


# Object introspection
print(dir(e1))