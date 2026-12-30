"""Day 4 - conditionals: if, elif, else (30 Dec 2026)

Fill in each function yourself. Run: python day04_conditionals.py
Goal: all three checks PASS. Type every line yourself.
"""

def grade(pass_percent):
    """Return grade: >=90 "A", >=75 "B", >=50 "C", else "F".
    grade(84.0) -> "B"
    """
    # TODO: if/elif/else chain, highest first
    return ""

def can_release(failed, critical_failed):
    """Return True only if failed == 0 and critical_failed == 0.
    Use and. can_release(0, 0) -> True, can_release(2, 0) -> False
    """
    # TODO
    return False

def severity(status_code):
    """200 -> "OK", 404 -> "NOT FOUND", 500 -> "SERVER ERROR", else "OTHER".
    """
    # TODO
    return ""

def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} -> got {got!r}, expected {expected!r}")
    return got == expected

if __name__ == "__main__":
    ok = [
        check("grade", grade(84.0), "B"),
        check("can release", can_release(0, 0), True),
        check("severity", severity(500), "SERVER ERROR"),
    ]
    print()
    print("Day 4 challenge complete. Report tonight: minutes, screen time, commits." if all(ok) else f"{sum(ok)}/3 checks passing. Keep going - zero is the only failure.")
