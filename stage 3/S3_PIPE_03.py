# S3_PIPE_03 - String normalization pipeline

def pipe(*fns):
    def pipeline(x):
        result = x
        for fn in fns:
            result = fn(result)
        return result
    return pipeline


def strip_text(s):
    return s.strip()

def to_lower(s):
    return s.lower()

def collapse_spaces(s):
    return " ".join(s.split())


if __name__ == "__main__":
    # Build pipeline
    normalize = pipe(strip_text, to_lower, collapse_spaces)

    # Apply to given input
    text = " Ala Ma Kota "
    output = normalize(text)

    print(output)
