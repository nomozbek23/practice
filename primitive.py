print("======= number =======")
# in Java, variable is a name of storage location
# in phyton variable is a name of reference

count = 100
print("count:", count)
count_type = type(count)
print(count_type)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
