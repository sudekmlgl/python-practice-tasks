# S2_FOR_03 - Sum until threshold

def sum_until(nums, threshold):
    total = 0

    for n in nums:
        if total + n > threshold:
            break
        total += n

    return total


if __name__ == "__main__":
    # Tests
    tests = [
        ([1, 2, 3, 4, 5], 6),     # 1+2+3 = 6, next would exceed
        ([5, 5, 5], 9),           # only first fits
        ([2, 2, 2], 10),          # all fit
        ([], 5),
    ]

    for nums, threshold in tests:
        print(f"nums={nums}, threshold={threshold} -> sum={sum_until(nums, threshold)}")
