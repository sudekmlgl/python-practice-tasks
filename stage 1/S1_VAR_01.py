x_int = 10
x_float = 3.14
x_str = "hello"
x_bool = True
x_list = [1, 2, 3]
x_tuple = (1, 2, 3)
x_dict = {"a": 1, "b": 2}
x_set = {1, 2, 3}

def my_function():
return "I am a function"

variables = [
x_int,
x_float,
x_str,
x_bool,
x_list,
x_tuple,
x_dict,
x_set,
my_function
]

for v in variables:
print(v, "->", type(v), type(v).name)
# Python is dynamically typed: variable types are determined at runtime.
