S1_VAR_04 - is vs ==
a = [1, 2, 3]
b = [1, 2, 3]

print("a == b:", a == b)
print("a is b:", a is b)

print("-" * 30)

c = a
print("a == c:", a == c)
print("a is c:", a is c)

#'==' compares values, 'is' compares object identity (memory reference).