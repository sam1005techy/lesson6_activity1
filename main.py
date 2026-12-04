
# 1) Store values in `a`, `b`, and `c`.
a=4
b=8
c=16
# 2) Check an AND condition using `a and b and c`:
if(a and b and c ):

# - This becomes True only if all three values are treated as True.

# - If the condition is True, print the “all true” message.
    print("all true")
# - Otherwise, print the “at least one false” message.
else:
    print("this is a false statement")
# 3) Re-assign (change) new values to `a`, `b`, and `c` for the next checks.
a=17
b=21
c=29
# 4) Check an OR condition: `a > 0 or b > 0`
if (a>0 or b>0):

# - If at least one of them is greater than 0, print the “either is greater than 0” message.
    print("either is greater than 0")
# - Otherwise, print the “no number is greater than 0” message.
else:
    print("no number is greater than 0")
# 5) Check another OR condition: `b > 0 or c > 0`
if(b>0 or c>0):

# - If at least one of them is greater than 0, print the “either is greater than 0” message.
    print("either is greater than 0")
# - Otherwise, print the “no number is greater than 0” message
else:
    print("no number is greater than 0")