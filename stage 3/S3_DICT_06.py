# S3_DICT_06 - Group by property

def group_by(items, key):
    result = {}

    for item in items:
        if key not in item:
            continue

        value = item[key]

        if value in result:
            result[value].append(item)
        else:
            result[value] = [item]

    return result


if __name__ == "__main__":
    # Tests
    users = [
        {"id": 1, "name": "Alice", "role": "admin"},
        {"id": 2, "name": "Bob", "role": "user"},
        {"id": 3, "name": "Eve", "role": "admin"},
        {"id": 4, "name": "Mallory", "role": "user"},
    ]

    import json
    print(json.dumps(group_by(users, "role"), indent=2))
