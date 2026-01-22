# S2_FOR_06 - Sum nested lists (matrix)

def sum_nested(matrix):
    total = 0

    for row in matrix:
        if not isinstance(row, list):
            return None

        for value in row:
            total += value

    return total


if __name__ == "__main__":
    # Tests
    tests = [
        [[1, 2], [3, 4]],
        [[-1, 5], [10]],
        [],
        [[1, 2], "not a list", [3]],
    ]

    for t in tests:
        print(f"matrix={t} -> sum={sum_nested(t)}")
