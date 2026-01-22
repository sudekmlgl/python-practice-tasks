# S2_FOR_04 - Count occurrences (histogram)

def count_occurrences(values):
    counts = {}

    for v in values:
        if v in counts:
            counts[v] += 1
        else:
            counts[v] = 1

    return counts


if __name__ == "__main__":
    # Tests
    tests = [
        [1, 2, 2, 3, 1, 1],
        ["a", "b", "a", "c", "b", "a"],
        [],
    ]

    for t in tests:
        print(f"input={t} -> counts={count_occurrences(t)}")
