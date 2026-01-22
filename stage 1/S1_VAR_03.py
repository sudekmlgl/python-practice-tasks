# S1_VAR_03 - Mutability: list vs tuple

my_list = [1, 2, 3]
print("Original list:", my_list)

my_list[0] = 99
print("Modified list:", my_list)

print("-" * 30)

my_tuple = (1, 2, 3)
print("Original tuple:", my_tuple)

# This will cause an error because tuples are immutable
my_tuple[0] = 99
# Lists are mutable (can be changed), tuples are immutable (cannot be changed).
