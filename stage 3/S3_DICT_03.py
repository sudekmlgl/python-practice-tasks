# S3_DICT_03 - Pick keys

def pick(d, keys):
    result = {}

    for k in keys:
        if k in d:
            result[k] = d[k]

    return result


if __name__ == "__main__":
    # Tests
    data = {
        "id": 1,
        "name": "Alice",
        "email": "alice@example.com",
        "active": True
    }

    keys_to_pick = ["id", "name", "age"]

    print(pick(data, keys_to_pick))
