"""Day 1 - for and while loops (27 Dec 2026)

Fill in each function yourself. Run this file after each one:
    python day01_loops.py
Goal: all three checks print PASS. No copy-paste from anywhere -
type the loops, break them, fix them.
"""


def numbers_with_for():
    """Return a list [1, 2, ..., 10] built with a for loop."""
    # TODO: your for loop here
    numbers = []
    for num in range(1,11):
        numbers.append(num)
    return numbers


def numbers_with_while():
    """Return a list [1, 2, ..., 10] built with a while loop.
    Remember to increase your counter, or it never ends."""
    # TODO: your while loop here
    numbers = []
    num=1
    while num <=10:
        numbers.append(num)
        num+=1
    return numbers


def count_results(results):
    """Count PASS and FAIL in a list like ["PASS", "FAIL", "PASS"].
    Return a tuple: (pass_count, fail_count)."""
    # TODO: loop through results and count
    pass_count = 0
    fail_count = 0

    for result in results:
        if result == "PASS":
            pass_count += 1
        elif result == "FAIL":
            fail_count+=1
    return (pass_count, fail_count)


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} -> got {got}, expected {expected}")
    return got == expected


if __name__ == "__main__":
    results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]
    ok = [
        check("for loop 1-10", numbers_with_for(), list(range(1, 11))),
        check("while loop 1-10", numbers_with_while(), list(range(1, 11))),
        check("count PASS/FAIL", count_results(results), (3, 2)),
    ]
    print()
    if all(ok):
        print("Day 1 challenge complete. Report tonight: minutes, screen time, commits.")
    else:
        print(f"{sum(ok)}/3 checks passing. Keep going - zero is the only failure.")