# S3_PIPE_02 - Implement compose(*fns)

def compose(*fns):
    def composed(x):
        result = x
        for fn in reversed(fns):
            result = fn(result)
        return result
    return composed

def pipe(*fns):
    def pipeline(x):
        result = x
        for fn in fns:
            result = fn(result)
        return result
    return pipeline


if __name__ == "__main__":
    # Same example functions as pipe
    def double(x):
        return x * 2

    def increment(x):
        return x + 1

    def square(x):
        return x * x

    p = pipe(double, increment, square)
    c = compose(double, increment, square)

    # Compare results
    print("pipe result:", p(2))
    print("compose result:", c(2))
