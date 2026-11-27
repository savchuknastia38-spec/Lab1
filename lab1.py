# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
PY
# Лабораторна робота №1

# 1. Перша програма
print("Hello, World!")

# 2. Змінні вбудованих типів
variables = {
    "integer": 42,
    "real": 3.14,
    "complex_number": 2 + 3j,
    "text": "Привіт",
    "flag": True,
    "nothing": None,
    "my_list": [1, 2, 3],
    "my_tuple": (1, 2, 3),
    "my_range": range(5),
    "my_set": {1, 2, 3},
    "my_frozenset": frozenset([1, 2, 3]),
    "my_dict": {"a": 1, "b": 2},
    "my_bytes": b"abc",
    "my_bytearray": bytearray(b"abc"),
    "my_memoryview": memoryview(b"abc"),
}

print("\n--- Змінні та їх типи ---")
for name, value in variables.items():
    print(f"{name} = {value!r} -> {type(value).__name__}")

# 3. Оператори
a, b = 17, 5

print("\n--- Арифметичні ---")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)
print("+a =", +a)
print("-a =", -a)

print("\n--- Порівняння ---")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

print("\n--- Логічні ---")
print("True and False:", True and False)
print("True or False:", True or False)
print("not True:", not True)

print("\n--- Побітові ---")
print("a & b =", a & b)
print("a | b =", a | b)
print("a ^ b =", a ^ b)
print("~a =", ~a)
print("a << 1 =", a << 1)
print("a >> 1 =", a >> 1)

print("\n--- Присвоєння ---")
x = 20
print("x = 20 ->", x)
x += 5
print("x += 5 ->", x)
x -= 3
print("x -= 3 ->", x)
x *= 2
print("x *= 2 ->", x)
x /= 4
print("x /= 4 ->", x)
x //= 2
print("x //= 2 ->", x)
x %= 3
print("x %= 3 ->", x)
x **= 3
print("x **= 3 ->", x)

y = 12
y &= 10
print("y &= 10 ->", y)
y |= 5
print("y |= 5 ->", y)
y ^= 3
print("y ^= 3 ->", y)
y <<= 2
print("y <<= 2 ->", y)
y >>= 1
print("y >>= 1 ->", y)

# Оператор := (Python 3.8+)
if (length := len("Python")) > 3:
    print("length :=", length)

print("\n--- Належності ---")
numbers = [1, 2, 3]
print("2 in numbers:", 2 in numbers)
print("5 not in numbers:", 5 not in numbers)

print("\n--- Тотожності ---")
first = [1, 2]
second = first
third = [1, 2]
print("first is second:", first is second)
print("first is not third:", first is not third)
print("first == third:", first == third)