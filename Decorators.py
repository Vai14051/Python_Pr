def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper
# it just optimized this 15 into single line 
@my_decorator
def say_hello():
    print("Hello!")

say_hello()

#here we have optimized the code into small code 
# f= my_decorator(say_hello)
# f();


# ____________________________________________decorators with arguements
def repeat(n):
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("world")
