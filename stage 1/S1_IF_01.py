# S1_IF_01 - Shipping cost

def shipping_cost(weight_kg, is_member):
    # Validate weight
    if not isinstance(weight_kg, (int, float)):
        return None
    if weight_kg <= 0:
        return None

    # Base cost
    if weight_kg <= 1:
        cost = 10
    elif weight_kg <= 5:
        cost = 20
    else:
        cost = 30

    # Member discount
    if is_member:
        cost = cost * 0.8

    return cost


# Tests (at least 6, including boundary values)
tests = [
    (0, False),
    (-1, True),
    (0.5, False),
    (1, True),
    (5, False),
    (5.1, True),
    ("3", False),
]

for weight, member in tests:
    result = shipping_cost(weight, member)
    print(f"weight={weight!r}, member={member} -> cost={result}")
