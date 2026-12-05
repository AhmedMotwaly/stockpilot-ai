"""Day 4 practice: catch a bad count value instead of crashing.

A counter typed "12 pcs" on the count sheet instead of 12.
int() cannot turn that text into a number, so Python raises a ValueError.
try/except catches the error, reports the bad value, and lets the script continue.

Receiving analogy used in the lesson:
    A = unload the cartons        (outside try: always runs)
    B = call the purchase specialist (the risky step)
    C = print the GRN             (skipped if B fails)
    D = plan B: do not receive    (runs only if B fails)
    E = say goodbye to the driver (outside try: always runs)

Change the value of `counted` to "12" and run again to compare.
All values are simulated.
"""

counted = "12 pcs"

print("Start count")                      # A
try:
    units = int(counted)                  # B
    print("Units:", units)                # C
except ValueError:
    print("Bad count value:", counted)    # D
print("Next item")                        # E
