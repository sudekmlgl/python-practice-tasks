S1_VAR_06 - Safe conversion: int() / float()
def to_int_or_none(s):
try:
if s is None:
return None
return int(s)
except:
return None

test_values = ["12", " 12 ", "12x", "", None]

for v in test_values:
result = to_int_or_none(v)
print(f"Input: {v!r:>5} -> Output: {result}")
# try/except allows safe conversion without crashing the program.
