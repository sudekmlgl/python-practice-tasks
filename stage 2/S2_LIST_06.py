# S2_LIST_06 - Transform records

def active_user_names(users):
    return sorted(
        [user["name"].upper() for user in users if user.get("active")]
    )


if __name__ == "__main__":
    # Tests
    users = [
        {"id": 1, "name": "Alice", "active": True},
        {"id": 2, "name": "bob", "active": False},
        {"id": 3, "name": "charlie", "active": True},
        {"id": 4, "name": "Dave", "active": True},
    ]

    print(active_user_names(users))
