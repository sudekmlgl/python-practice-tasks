# S3_DICT_01 - Safe get by dotted path

def get_path(obj, path, fallback):
    current = obj

    for key in path.split("."):
        if not isinstance(current, dict):
            return fallback
        if key not in current:
            return fallback
        current = current[key]

    return current


if __name__ == "__main__":
    # Tests
    data = {
        "a": {
            "b": {
                "c": 42
            }
        }
    }

    tests = [
        ("a.b.c", None),
        ("a.b", None),
        ("a.x.c", "NOT_FOUND"),
        ("a.b.c.d", "NOPE"),
    ]

    for p, fb in tests:
        print(f"path='{p}' -> result={get_path(data, p, fb)}")
