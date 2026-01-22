# S3_LAM_01 - Convert to lambdas

# Lambdas
square = lambda n: n * n
is_odd = lambda n: n % 2 == 1
greet = lambda name: f"Hello, {name}!"


if __name__ == "__main__":
    # Tests for square
    print(square(2))
    print(square(5))
    print(square(-3))

    print("-" * 30)

    # Tests for is_odd
    print(is_odd(1))
    print(is_odd(2))
    print(is_odd(7))

    print("-" * 30)

    # Tests for greet
    print(greet("Alice"))
    print(greet("Bob"))
    print(greet("Ola"))
