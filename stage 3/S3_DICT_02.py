# S3_DICT_02 - Merge defaults (shallow)

def merge_defaults(defaults, overrides):
    return {**defaults, **overrides}


if __name__ == "__main__":
    # Tests
    defaults = {
        "host": "localhost",
        "port": 5432,
        "debug": False
    }

    overrides = {
        "port": 5433,
        "debug": True
    }

    result = merge_defaults(defaults, overrides)

    print("defaults:", defaults)
    print("overrides:", overrides)
    print("merged:", result)
