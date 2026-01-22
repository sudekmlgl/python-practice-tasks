# S3_LAM_04 - Sum of squares of even numbers

from functools import reduce

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5, 6, 7, 8]

    # Step 1: filter even numbers
    evens = list(filter(lambda x: x % 2 == 0, nums))
    print("Evens:", evens)

    # Step 2: square them
    squares = list(map(lambda x: x * x, evens))
    print("Squares:", squares)

    # Step 3: sum them (using reduce)
    total = reduce(lambda a, b: a + b, squares, 0)
    print("Sum of squares:", total)
