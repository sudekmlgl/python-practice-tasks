# S3_PIPE_06 - Safe pipeline (pipe_safe)

def pipe_safe(*fns):
    def pipeline(x):
        result = x
        try:
            for fn in fns:
                result = fn(result)
            return {"ok": True, "value": result}
        except Exception as e:
            return {"ok": False, "error": str(e)}
    return pipeline


if __name__ == "__main__":
    # Example functions
    def to_int(s):
        return int(s)

    def reciprocal(n):
        if n == 0:
            raise ValueError("division by zero")
        return 1 / n

    def double(x):
        return x * 2

    # Build safe pipeline
    safe_p = pipe_safe(to_int, reciprocal, double)

    # Tests
    tests = ["4", "0", "x"]

    for t in tests:
        print(f"input={t!r} -> result={safe_p(t)}")
