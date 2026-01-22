# S3_PIPE_05 - Log line pipeline (parse -> filter -> extract)

def parse_line(line):
    """
    "INFO: user=42 action=login"
    -> {"level": "INFO", "user": "42", "action": "login"}
    """
    try:
        level_part, rest = line.split(":", 1)
        parts = rest.strip().split()

        data = {"level": level_part}

        for part in parts:
            if "=" in part:
                k, v = part.split("=", 1)
                data[k] = v

        return data
    except:
        return None


def extract_info_user_ids(lines):
    parsed = (parse_line(line) for line in lines)

    # filter only valid INFO entries
    info_entries = (
        entry for entry in parsed
        if entry and entry.get("level") == "INFO"
    )

    user_ids = []
    for entry in info_entries:
        try:
            user_id_str = entry.get("user")
            if user_id_str is not None:
                user_ids.append(int(user_id_str))
        except:
            continue  # drop invalid user ids

    return user_ids


if __name__ == "__main__":
    # Tests
    logs = [
        "INFO: user=42 action=login",
        "DEBUG: user=99 action=test",
        "INFO: user=abc action=login",
        "INFO: action=logout",
        "INFO: user=7 action=login",
    ]

    result = extract_info_user_ids(logs)
    print(result)
