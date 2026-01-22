# S1_VAR_07 - NaN and math.isnan

import math

# First NaN
nan1 = float("nan")

# Second NaN using division, with safe fallback
try:
    nan2 = 0.0 / 0.0
except ZeroDivisionError:
    nan2 = float("nan")

print("nan1:", nan1)
print("nan2:", nan2)

print("-" * 30)

print("nan1 == nan1:", nan1 == nan1)
print("nan2 == nan2:", nan2 == nan2)

print("-" * 30)

print("math.isnan(nan1):", math.isnan(nan1))
print("math.isnan(nan2):", math.isnan(nan2))
# NaN is never equal to itself; use math.isnan() to detect it.
