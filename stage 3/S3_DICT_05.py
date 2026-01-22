# S3_DICT_05 - Invert with collisions

def invert(d):
    result = {}

    for key, value in d.items():
        if value in result:
            result[value].append(key)
        else:
            result[value] = [key]

    return result


if __name__ == "__main__":
    # Tests
    data1 = {"a": 1, "b": 1, "c": 2}
    data2 = {"x": "on", "y": "off", "z": "on"}
    data3 = {}

    print(invert(data1))
    print(invert(data2))
    print(invert(data3))
