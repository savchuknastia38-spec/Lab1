# Лабораторна робота №1
print("Hello, World!")

variables = dict(integer=42, real=3.14, complex_number=2 + 3j, text="Привіт", flag=True,
                 nothing=None, my_list=[1, 2, 3], my_tuple=(1, 2, 3), my_range=range(5),
                 my_set={1, 2, 3}, my_frozenset=frozenset([1, 2, 3]), my_dict={"a": 1, "b": 2},
                 my_bytes=b"abc", my_bytearray=bytearray(b"abc"), my_memoryview=memoryview(b"abc"))
print("\n--- Змінні та їх типи ---")
for name, value in variables.items():
    print(f"{name} = {value!r} -> {type(value).__name__}")

a, b = 17, 5
groups = {
    "Арифметичні": "a+b a-b a*b a/b a//b a%b a**b +a -a",
    "Порівняння": "a==b a!=b a>b a<b a>=b a<=b",
    "Побітові": "a&b a|b a^b ~a a<<1 a>>1",
}
for title, expressions in groups.items():
    print(f"\n--- {title} ---")
    for e in expressions.split():
        print(e, "=", eval(e))

print("\n--- Логічні ---")
print("True and False:", True and False)
print("True or False:", True or False)
print("not True:", not True)

print("\n--- Присвоєння ---")
x = 20
print("x = 20 ->", x)
for op in "+=5 -=3 *=2 /=4 //=2 %=3 **=3".split():
    exec("x " + op)
    print("x", op, "->", x)
y = 12
for op in "&=10 |=5 ^=3 <<=2 >>=1".split():
    exec("y " + op)
    print("y", op, "->", y)
if (length := len("Python")) > 3:
    print("length :=", length)

print("\n--- Належності ---")
print("2 in [1, 2, 3]:", 2 in [1, 2, 3])
print("5 not in [1, 2, 3]:", 5 not in [1, 2, 3])

print("\n--- Тотожності ---")
first, third = [1, 2], [1, 2]
second = first
print("first is second:", first is second)
print("first is not third:", first is not third)
print("first == third:", first == third)
