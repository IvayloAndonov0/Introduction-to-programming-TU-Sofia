import math

import length
import integers
import temperature
import pricing
import motion
import mathops
import timeunits
import shapes


# ---------- Helpers ----------

def read_number(prompt, positive=False):
    while True:
        try:
            value = float(input(prompt))
            if positive and value <= 0:
                raise ValueError
            return value
        except ValueError:
            print("Please enter a positive number." if positive else "Please enter a number.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


# ---------- Задача 1: обиколки на фигури ----------

def task1():
    while True:
        print("\n1. Triangle\n2. Square\n3. Rectangle\n4. Rhombus\n5. Trapezoid\n0. Back")
        choice = input("Choose a figure: ")
        if choice == "1":
            a = read_number("Side a: ", True)
            b = read_number("Side b: ", True)
            c = read_number("Side c: ", True)
            if a + b > c and a + c > b and b + c > a:
                print(f"Triangle perimeter = {a + b + c}")
            else:
                print("These sides cannot form a triangle.")
        elif choice == "2":
            a = read_number("Side: ", True)
            print(f"Square perimeter = {4 * a}")
        elif choice == "3":
            a = read_number("Side a: ", True)
            b = read_number("Side b: ", True)
            print(f"Rectangle perimeter = {2 * (a + b)}")
        elif choice == "4":
            a = read_number("Side: ", True)
            print(f"Rhombus perimeter = {4 * a}")
        elif choice == "5":
            a = read_number("Base a: ", True)
            b = read_number("Base b: ", True)
            c = read_number("Leg c: ", True)
            d = read_number("Leg d: ", True)
            print(f"Trapezoid perimeter = {a + b + c + d}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# ---------- Задача 2: мерни единици за дължина (пакет length) ----------

def task2():
    units = ", ".join(length.UNITS)
    value = read_number("Value: ")
    from_unit = input(f"From unit ({units}): ")
    to_unit = input(f"To unit ({units}): ")
    if from_unit not in length.UNITS or to_unit not in length.UNITS:
        print("Unknown unit.")
        return
    print(f"{value} {from_unit} = {length.convert(value, from_unit, to_unit)} {to_unit}")


# ---------- Задача 3: обеми на тела ----------

def task3():
    while True:
        print("\n1. Cube\n2. Rectangular box\n3. Cylinder\n4. Cone\n5. Sphere\n0. Back")
        choice = input("Choose a solid: ")
        if choice == "1":
            a = read_number("Edge: ", True)
            print(f"Cube volume = {a ** 3}")
        elif choice == "2":
            a = read_number("Length: ", True)
            b = read_number("Width: ", True)
            c = read_number("Height: ", True)
            print(f"Box volume = {a * b * c}")
        elif choice == "3":
            r = read_number("Radius: ", True)
            h = read_number("Height: ", True)
            print(f"Cylinder volume = {math.pi * r ** 2 * h:.2f}")
        elif choice == "4":
            r = read_number("Radius: ", True)
            h = read_number("Height: ", True)
            print(f"Cone volume = {math.pi * r ** 2 * h / 3:.2f}")
        elif choice == "5":
            r = read_number("Radius: ", True)
            print(f"Sphere volume = {4 / 3 * math.pi * r ** 3:.2f}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


# ---------- Задача 4: три цели числа (пакет integers) ----------

def task4():
    a = read_int("First integer: ")
    b = read_int("Second integer: ")
    c = read_int("Third integer: ")
    print(f"Sum = {integers.total(a, b, c)}")
    print(f"Product = {integers.product(a, b, c)}")
    print(f"Average = {integers.average(a, b, c):.2f}")
    print(f"Max = {integers.maximum(a, b, c)}")
    print(f"Min = {integers.minimum(a, b, c)}")


# ---------- Задача 5: температура (пакет temperature) ----------

def task5():
    print("1. Celsius\n2. Fahrenheit\n3. Kelvin")
    choice = input("Input scale: ")
    t = read_number("Temperature: ")
    if choice == "1":
        print(f"{t} °C = {temperature.celsius.to_fahrenheit(t):.2f} °F"
              f" = {temperature.celsius.to_kelvin(t):.2f} K")
    elif choice == "2":
        print(f"{t} °F = {temperature.fahrenheit.to_celsius(t):.2f} °C"
              f" = {temperature.fahrenheit.to_kelvin(t):.2f} K")
    elif choice == "3":
        if t < 0:
            print("Kelvin cannot be negative.")
            return
        print(f"{t} K = {temperature.kelvin.to_celsius(t):.2f} °C"
              f" = {temperature.kelvin.to_fahrenheit(t):.2f} °F")
    else:
        print("Invalid choice.")


# ---------- Задача 6: крайна цена (пакет pricing) ----------

def task6():
    price = read_number("Price: ", True)
    print("1. Add VAT\n2. Discount\n3. Markup")
    choice = input("Operation: ")
    percent = read_number("Percent: ")
    if choice == "1":
        print(f"Price with VAT = {pricing.add_vat(price, percent):.2f}")
    elif choice == "2":
        print(f"Price after discount = {pricing.apply_discount(price, percent):.2f}")
    elif choice == "3":
        print(f"Price after markup = {pricing.apply_markup(price, percent):.2f}")
    else:
        print("Invalid choice.")


# ---------- Задача 7: скорост, път, време (пакет motion) ----------

def task7():
    print("1. Speed\n2. Distance\n3. Time")
    choice = input("Calculate: ")
    if choice == "1":
        s = read_number("Distance (km): ", True)
        t = read_number("Time (h): ", True)
        print(f"Speed = {motion.speed(s, t):.2f} km/h")
    elif choice == "2":
        v = read_number("Speed (km/h): ", True)
        t = read_number("Time (h): ", True)
        print(f"Distance = {motion.distance(v, t):.2f} km")
    elif choice == "3":
        s = read_number("Distance (km): ", True)
        v = read_number("Speed (km/h): ", True)
        print(f"Time = {motion.duration(s, v):.2f} h")
    else:
        print("Invalid choice.")


# ---------- Задача 8: математически операции (пакет mathops) ----------

def task8():
    print("1. Power\n2. Root\n3. Absolute value\n4. Remainder")
    choice = input("Operation: ")
    try:
        if choice == "1":
            x = read_number("Base: ")
            n = read_number("Exponent: ")
            print(f"Result = {mathops.power(x, n)}")
        elif choice == "2":
            x = read_number("Number: ")
            n = read_int("Root degree: ")
            print(f"Result = {mathops.root(x, n)}")
        elif choice == "3":
            x = read_number("Number: ")
            print(f"Result = {mathops.absolute(x)}")
        elif choice == "4":
            a = read_int("Dividend: ")
            b = read_int("Divisor: ")
            print(f"Result = {mathops.remainder(a, b)}")
        else:
            print("Invalid choice.")
    except (ValueError, ZeroDivisionError) as e:
        print(e)


# ---------- Задача 9: мерни единици за време (пакет timeunits) ----------

def task9():
    units = ", ".join(timeunits.UNITS)
    value = read_number("Value: ")
    from_unit = input(f"From unit ({units}): ")
    to_unit = input(f"To unit ({units}): ")
    if from_unit not in timeunits.UNITS or to_unit not in timeunits.UNITS:
        print("Unknown unit.")
        return
    print(f"{value} {from_unit} = {timeunits.convert(value, from_unit, to_unit)} {to_unit}")


# ---------- Задача 10: лице и обиколка (пакет shapes) ----------

def task10():
    print("1. Square\n2. Rectangle\n3. Triangle\n4. Circle")
    choice = input("Choose a figure: ")
    if choice == "1":
        a = read_number("Side: ", True)
        area, perimeter = shapes.square.area(a), shapes.square.perimeter(a)
    elif choice == "2":
        a = read_number("Side a: ", True)
        b = read_number("Side b: ", True)
        area, perimeter = shapes.rectangle.area(a, b), shapes.rectangle.perimeter(a, b)
    elif choice == "3":
        a = read_number("Side a: ", True)
        b = read_number("Side b: ", True)
        c = read_number("Side c: ", True)
        if not shapes.triangle.is_valid(a, b, c):
            print("These sides cannot form a triangle.")
            return
        area, perimeter = shapes.triangle.area(a, b, c), shapes.triangle.perimeter(a, b, c)
    elif choice == "4":
        r = read_number("Radius: ", True)
        area, perimeter = shapes.circle.area(r), shapes.circle.perimeter(r)
    else:
        print("Invalid choice.")
        return
    print(f"Area = {area:.2f}, Perimeter = {perimeter:.2f}")


# ---------- Menu ----------

TASKS = {
    "1": task1, "2": task2, "3": task3, "4": task4, "5": task5,
    "6": task6, "7": task7, "8": task8, "9": task9, "10": task10,
}

if __name__ == "__main__":
    while True:
        choice = input("\nTask number (1-10) or 0 to exit: ")
        if choice == "0":
            break
        if choice in TASKS:
            TASKS[choice]()
        else:
            print("Invalid task.")
