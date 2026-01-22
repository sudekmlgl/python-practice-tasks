# S2_FOR_05 - Multiplication table 10x10

if __name__ == "__main__":
    for i in range(1, 11):
        for j in range(1, 11):
            print(f"{i * j:4}", end="")
        print()
