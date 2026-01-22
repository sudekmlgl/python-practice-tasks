# S2_LIST_05 - Stats

def stats(nums):
    if not nums:
        return None

    total = sum(nums)
    minimum = min(nums)
    maximum = max(nums)
    average = total / len(nums)

    return {
        "min": minimum,
        "max": maximum,
        "avg": average,
        "sum": total
    }


# Tests (including negative numbers)
tests = [
    [1, 2, 3, 4, 5],
    [-5, -2, -10, 0],
    [10],
    [],
]

for t in tests:
    print(f"input={t} -> stats={stats(t)}")
