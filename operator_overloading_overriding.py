class point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def sum(self,p):
        return point((self.x+p.x), (self.y+p.y))
    def print_point(self):
        return f"X is {self.x} and Y is {self.y}"
    def __add__(self,p):
        return point(self.x + p.x, self.y+p.y)

p1 = point(2,3)
p2 =point(5,4)

# p= p1.sum(p2) # retuns the sum of p1 and p2 together 


# operator overloading 
p =p1+p2 # we overloaded the + operator by writing ___add____ function 

print(p.print_point())