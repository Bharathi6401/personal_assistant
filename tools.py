from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b

@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b

@tool
def subtract(a: int, b: int) -> int:
    """Subtract the second number from the first."""
    return a-b

@tool
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b
   
   
if __name__ == "__main__":   
    print(add.invoke({"a": 100, "b": 200}))
    print(subtract.invoke({"a": 200, "b": 100}))
    print(multiply.invoke({"a": 250, "b": 4}))
    print(divide.invoke({"a": 10, "b": 2}))


# def add(a, b):
#     return a + b

# def multiply(a, b):
#     return a * b

# def subtract(a, b):
#     return a - b

# def divide(a, b):
#     if b == 0:
#         raise ZeroDivisionError("Cannot divide by zero")
#     return a / b

# if __name__ == "__main__":
#     print(add(100, 200))
#     print(subtract(200, 100))
#     print(multiply(250, 4))

#     try:
#         print(divide(10, 0))
#     except ZeroDivisionError as e:
#         print("Error:", e)
