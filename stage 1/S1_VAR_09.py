# S1_VAR_09 - Type hints are not runtime enforcement

def add(a: int, b: int) -> int:
    return a + b


print("add(2, 3) =", add(2, 3))

print("add('hello', 'world') =", add("hello", "world"))
# Type hints are for readability and tooling; Python does not enforce them at runtime.
