# S2_LIST_04 - Flatten one level

def flatten1(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            for sub in item:
                result.append(sub)
        else:
            result.append(item)

    return result


# Tests
tests = [
    [1, [2, 3], 4],
    [[1, 2], [3, 4]],
    [1, [2, [3, 4]]],  # inner list should NOT be flattened
    [],
]

for t in tests:
    print(f"input={t} -> output={flatten1(t)}")
