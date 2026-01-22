# S2_LIST_02 - Deduplicate without set

def unique(values):
    result = []

    for v in values:
        if v not in result:
            result.append(v)

    return result


# Tests
tests = [
    [1, 2, 2, 3, 1, 4],
    ["a", "b", "a", "c", "b"],
    [],
    [1, 1, 1, 1],
]

for t in tests:
    print(f"input={t} -> output={unique(t)}")
