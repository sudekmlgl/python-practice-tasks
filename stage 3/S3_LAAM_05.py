S3_LAM_05 - Higher-order predicate
def at_least(min_value):
return lambda x: x >= min_value

Test data
nums = [1, 3, 5, 7, 9]

Create predicates
at_least_5 = at_least(5)
at_least_8 = at_least(8)

Use with filter
result_5 = list(filter(at_least_5, nums))
result_8 = list(filter(at_least_8, nums))

print("nums:", nums)
print("at least 5:", result_5)
print("at least 8:", result_8)