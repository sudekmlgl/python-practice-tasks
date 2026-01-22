# S1_VAR_02 - Rebinding & dynamic typing

x = 10
print("x:", x, "| type:", type(x).__name__)

x = 3.5
print("x:", x, "| type:", type(x).__name__)

x = "hello"
print("x:", x, "| type:", type(x).__name__)

x = [1, 2, 3]
print("x:", x, "| type:", type(x).__name__)

# Python allows rebinding:
# the same variable name can refer to different types at runtime.
