# S3_DICT_04 - Omit keys

def omit(d, keys):
    result = {}

    for k, v in d.items():
        if k not in keys:
            result[k] = v

    return result


if __name__ == "__main__":
    # Tests
    data = {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
        "active": True
    }

    keys_to_omit = ["email", "active"]

    print(omit(data, keys_to_omit))
