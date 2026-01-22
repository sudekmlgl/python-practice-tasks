# S3_LAM_06 - Map values in a dict

def map_values(d, fn):
    return {k: fn(v) for k, v in d.items()}


# Tests
data = {
    "a": 1,
    "b": 2,
    "c": 3
}

# Using lambda
result1 = map_values(data, lambda x: x * 10)
print(result1)

# Using normal function
def square(x):
    return x * x

result2 = map_values(data, square)
print(result2)
