# S1_VAR_05 - Truthiness

def is_truthy(v):
    return bool(v)


test_values = [0, 1, "", "0", [], [0], {}, None]

for value in test_values:
    print(f"Value: {value!r:>6} -> is_truthy: {is_truthy(value)}")
# In Python, some values are considered False in boolean context (falsy),
# such as 0, empty containers, and None. Everything else is truthy.
