# S1_VAR_10 - Mini inspector

def inspect(v):
    info = {}

    info["type_name"] = type(v).__name__
    info["is_none"] = v is None
    info["is_callable"] = callable(v)

    # Check if iterable
    try:
        iter(v)
        info["is_iterable"] = True
    except:
        info["is_iterable"] = False

    info["truthy"] = bool(v)

    return info


# Test values (at least 10)
test_values = [
    0,
    1,
    "",
    "hello",
    [],
    [1, 2],
    {},
    {"a": 1},
    None,
    lambda x: x
]

# Pretty print results
for v in test_values:
    print(f"Value: {v!r}")
    result = inspect(v)
    for key, value in result.items():
        print(f"  {key}: {value}")
    print("-" * 40)
