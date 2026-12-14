# print("======= number =======")
# # in Java, variable is a name of storage location
# # in phyton variable is a name of reference

# count = 100
# print("count:", count)
# count_type = type(count)
# print(count_type)
# print(f"the count: {count} and type: {count_type}")

# result1 = count.bit_count()  # method
# result2 = count.numerator  # state
# print(result1, result2)

# print("======= string =======")
# # METHODS: upper() lower() title() find() replace()

# course = "AI Python Fullstack"
# result = type(course)
# print(f"the result (1) {result}")

# result = course.title()
# print(f"the result: (2) {result}")

# # print("======= method =======")

# result = course.upper()
# print(f"the result: (3) {result}")

# result = course.replace("Fullstack", "MasterClass")
# print(f"the result: (4) {result}")
# # print(result)


print("======= boolean =======")
#  functions > type() input() bool() int() str()
y = input("Give your value for y:")
print("y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# TRUTHY vs FALSY value
# TRUTHY > True 100 -100 "MIT"
# Falsy > False 0 "" none

test_falsy = "" or False or None or 0
print(" test_falsy:", bool(test_falsy))

test_truthy = "MIT"
print(" test_truthy:", bool(test_truthy))
