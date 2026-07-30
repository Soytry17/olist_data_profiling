def decorator(func):
    def wrapper():
        print("Before the function is called.")
        func()
        print("After the function is called.")
    return wrapper

@decorator
def row():
    print("This is the row function.")
print("============= Decorator =============")
row()

# make sth uppercase

def shout(func:str):
    def wrapper(*args, **kwargs) -> str:
        return func(*args, **kwargs).upper()
    return wrapper

@shout
def greet(name: str):
    return f"Hello, {name}!"

print("============= Shout Decorator =============")
print(greet("SoyTry"))  