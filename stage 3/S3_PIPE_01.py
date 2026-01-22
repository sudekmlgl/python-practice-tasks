# S3_PIPE_01 - Implement pipe(*fns)

def pipe(*fns):
    def pipeline(x):
        result = x
        for fn in fns:
            result = fn(result)
        return result
    return pipeline


if __name__ == "__main__":
    # Example functions
    def double(x):
        return x * 2

    def increment(x):
        return x + 1

    def square(x):
        return x * x


    # Create pipeline: double -> increment -> square
    p = pipe(double, increment, square)

    # Tests
    print(p(2))   # square(increment(double(2))) = square(5) = 25
    print(p(3))   # square(increment(double(3))) = square(7) = 49
