import calculator


# Задача 1
def triangle_area(side, height):
    return side * height / 2


def square_area(side):
    return side * side


def rectangle_area(a, b):
    return a * b


def rhombus_area(side, height):
    return side * height


def trapezoid_area(a, b, height):
    return (a + b) * height / 2


def read_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive number.")


def figures_app():
    while True:
        print("\n1. Triangle\n2. Square\n3. Rectangle\n4. Rhombus\n5. Trapezoid\n0. Exit")
        choice = input("Choose a figure: ")

        if choice == "1":
            a = read_positive("Side: ")
            h = read_positive("Height to that side: ")
            print(f"Triangle area = {triangle_area(a, h)}")
        elif choice == "2":
            a = read_positive("Side: ")
            print(f"Square area = {square_area(a)}")
        elif choice == "3":
            a = read_positive("Side a: ")
            b = read_positive("Side b: ")
            print(f"Rectangle area = {rectangle_area(a, b)}")
        elif choice == "4":
            a = read_positive("Side: ")
            h = read_positive("Height: ")
            print(f"Rhombus area = {rhombus_area(a, h)}")
        elif choice == "5":
            a = read_positive("Base a: ")
            b = read_positive("Base b: ")
            h = read_positive("Height: ")
            print(f"Trapezoid area = {trapezoid_area(a, b, h)}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# Задача 2
def calculator_app():
    operations = {
        "+": calculator.add,
        "-": calculator.subtract,
        "*": calculator.multiply,
        "/": calculator.divide,
    }

    while True:
        try:
            a = int(input("\nFirst integer: "))
            op = input("Operation (+, -, *, /) or q to quit: ")
            if op == "q":
                break
            if op not in operations:
                print("Unknown operation.")
                continue
            b = int(input("Second integer: "))
            print(f"{a} {op} {b} = {operations[op](a, b)}")
        except ValueError:
            print("Please enter a whole number.")
        except ZeroDivisionError as e:
            print(e)


if __name__ == "__main__":
    figures_app()
    calculator_app()
