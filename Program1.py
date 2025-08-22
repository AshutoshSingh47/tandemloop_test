"""
Problem-1: Create a small
calculator which performs operations such as
Addition, Subtraction, Multiplication and Division using class

Calculator inputs :> "a", "b" and "type of operation"
Datatype :> "a" = double, "b" = double, "type of operation" = string
"""


class Calculator:
    def __init__(self, a: float, b: float):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def division(self):
        return self.a / self.b

    def multiply(self):
        return self.a * self.b


def main():
    a = float(input(f"Enter first number: "))
    b = float(input(f"Enter second number: "))
    op = input("Enter an operator (+, -, *, /): ")

    calc = Calculator(a, b)
    if op == "+":
        print(f"The sum of {a} and {b} is {calc.add()}")
    elif op == "-":
        print(f"The difference of {a} and {b} is {calc.subtract()}")
    elif op == "*":
        print(f"The product of {a} and {b} is {calc.multiply()}")
    elif op == "/":
        result = calc.divide()
        print(f"The division of {a} and {b} is {result}")
    else:
        print("Invalid operator")


if __name__ == "__main__":
    main()
