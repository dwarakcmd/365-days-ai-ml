"""Day 2 - variables, data types, input and print (28 Dec 2026)

Fill in each function yourself. Run this file after each one:
    python day02_variables.py
Goal: all three checks print PASS. Type every line yourself.
"""


def report_line(suite, total, passed):
    """Return one f-string line, e.g.:
    report_line("Login", 50, 42)
    -> "Login: 42/50 passed (84.0%), 8 failed"
    Compute failed and pass_percent inside. Do not hard-code 8 or 84.0.
    """
    # TODO: failed = ... ; pass_percent = ... ; return f"..."
    failed = total - passed
    pass_percent = (passed/total)*100
    return f"{suite}: {passed}/{total} passed ({pass_percent:.1f}%), {failed} failed"


def type_names():
    """Create suite = "Login", total = 50, pass_percent = 84.0.
    Return their type names as a tuple, e.g. ("str", "int", "float").
    Hint: type(suite).__name__
    """
    # TODO: create the three variables, return the tuple
    suite = "Login"
    total = 50
    pass_percent = 84.0
    return (type(suite).__name__, type(total).__name__,type(pass_percent).__name__)


def passed_from_input(text):
    """input() always returns a str. Convert text like "42" to an int
    and return it, so maths works. What error do you get if you
    forget int() and try "42" + 1? Write it in a comment below.
    """
    # TODO: return the converted value
    return int(text)


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} -> got {got!r}, expected {expected!r}")
    return got == expected


if __name__ == "__main__":
    ok = [
        check("report card", report_line("Login", 50, 42),
              "Login: 42/50 passed (84.0%), 8 failed"),
        check("variable types", type_names(), ("str", "int", "float")),
        check("input conversion", passed_from_input("42"), 42),
    ]
    print()
    if all(ok):
        print("Day 2 challenge complete. Report tonight: minutes, screen time, commits.")
    else:
        print(f"{sum(ok)}/3 checks passing. Keep going - zero is the only failure.")
