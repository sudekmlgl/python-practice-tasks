# S2_FOR_02 - Find first even

def find_first_even(nums):
    for n in nums:
        if isinstance(n, int) and n % 2 == 0:
            return n
    return None


if __name__ == "__main__":
    # Tests
    tests = [
        [1, 3, 5, 8, 10],
        [1, 3, 5],
        [],
        [7, 9, 2, 4],
    ]

    for t in tests:
        print(f"nums={t} -> first_even={find_first_even(t)}")
