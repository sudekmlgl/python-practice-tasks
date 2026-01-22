# S1_MC_01 - Day name using match/case

def day_name(n):
    match n:
        case 1:
            return "Monday"
        case 2:
            return "Tuesday"
        case 3:
            return "Wednesday"
        case 4:
            return "Thursday"
        case 5:
            return "Friday"
        case 6:
            return "Saturday"
        case 7:
            return "Sunday"
        case _:
            return None


# Tests
tests = [0, 1, 2, 5, 7, 8]

for t in tests:
    print(f"n={t} -> day={day_name(t)}")
