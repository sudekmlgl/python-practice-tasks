# S2_LIST_01 - Clean number strings

def clean_numbers(values):
    result = []

    for v in values:
        try:
            cleaned = v.strip()
            number = float(cleaned)
            result.append(number)
        except:
            pass  # ignore values that cannot be converted

    return result


# Tests
tests = [
    [" 1 ", "x", "2"],
    ["3.5", " ", "7", "abc", " 8.0 "],
    [],
]

for t in tests:
    print(f"input={t} -> output={clean_numbers(t)}")
