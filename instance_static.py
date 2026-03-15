class Employee:
    # we can access the class attributes from both indiuval object and class object
    company = "HP"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        # instance method deafult 
    def print_info(self):
        return f"the name is {self.name} and the salary is {self.salary}"
#  Static method 
    @staticmethod
        # without passing self 
    def sum(a,b):
        return a+b
    @classmethod
    # when we need the ref. of classmethod we can use this 
# this classmethod is refercing the class in itself and we cam able to change the deatils of the attribute 
    def print_company(cls):
        print(cls.company)
    @classmethod
    def change_company(cls,new_company):
        cls.company= new_company
        
        
        
        
        
        
e1 =Employee("Jack", 3455)
e2= Employee("Jill", 3455)
print(Employee.company)
# print(Employee.name)  this will throw because we don't have any variable 
print(e1.print_info())

print(e2.sum(2,23))
print(e2.company)
e2.change_company("HPCLL")
print(e2.company)