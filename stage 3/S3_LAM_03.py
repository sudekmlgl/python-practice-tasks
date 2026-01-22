# S3_LAM_03 - Closure factory

def make_adder(x):
    return lambda n: n + x


if __name__ == "__main__":
    # Create adders
    add10 = make_adder(10)
    add3 = make_adder(3)

    # Tests
    print(add10(5))   # 15
    print(add10(0))   # 10
    print(add10(-2))  # 8

    print("-" * 30)

    print(add3(5))    # 8
    print(add3(0))    # 3
    print(add3(-2))   # 1
