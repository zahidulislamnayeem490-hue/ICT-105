a = 15
b = 12

print("Types:")
print("type(a):", type(a))
print("type(b):", type(b))

print("\nBasic arithmetic:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)

c = int(a / b)
print("\nInteger result:")
print("c =", c)
print("type(c):", type(c))

c = float(c)
print("\nConverted to float:")
print("c =", c)
print("type(c):", type(c))

message = "The result of a divided by b is?"
print("\nString concatenation:")
print(message + " " + str(c))

print("\nComparisons:")
print("a > b:", a > b)
print("a == b:", a == b)
