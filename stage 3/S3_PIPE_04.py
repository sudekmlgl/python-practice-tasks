# S3_PIPE_04 - Iterable pipeline (generator-based)

def strip_items(items):
    for item in items:
        yield item.strip()


def to_float_safe(items):
    for item in items:
        try:
            yield float(item)
        except:
            continue   # skip junk


def double_items(items):
    for item in items:
        yield item * 2


def pipeline_sum(strings):
    step1 = strip_items(strings)
    step2 = to_float_safe(step1)
    step3 = double_items(step2)
    return sum(step3)


if __name__ == "__main__":
    # Input data
    data = [" 1 ", "x", " 2.5", "foo", "3"]

    result = pipeline_sum(data)
    print(result)
