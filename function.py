''' FUNCTIONS
(1) DEFINE VS CALL
(2) Parametr vs Argument
(3) Keyword & default arguments
(4) Scope
'''

print('== DEFINE VS CALL ===')
# build in function > print() type()
# Function - reusable block of code!
# Instead of block {) in JAVA, Python uses indentation!
# DEFINE - build

# DEFINE - parametr


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - argument
result1 = greet('Martin')
print(" result1:", result1)

result2 = greet('Martin')
print(" result2:", result2)
