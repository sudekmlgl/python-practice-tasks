# S1_VAR_08 - Big integers

big_int = 10 ** 100

print("Big integer value:")
print(big_int)

print("-" * 30)

print("Type of big_int:", type(big_int).__name__)
print("Number of digits:", len(str(big_int)))

print("-" * 30)

big_float = float(big_int)

print("Big float value:")
print(big_float)

print("Type of big_float:", type(big_float).__name__)
# Python integers have arbitrary precision, so there is no MAX_SAFE_INTEGER.
# Floats have limited precision and may lose exact value for very large numbers.
