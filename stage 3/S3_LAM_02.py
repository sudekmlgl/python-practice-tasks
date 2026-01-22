# S3_LAM_02 - Sort by key using lambda

if __name__ == "__main__":
    people = [
        {"name": "Alice", "age": 30},
        {"name": "Bob", "age": 25},
        {"name": "Charlie", "age": 35},
        {"name": "Dave", "age": 20},
    ]

    sorted_people = sorted(people, key=lambda p: p["age"])

    print(sorted_people)
