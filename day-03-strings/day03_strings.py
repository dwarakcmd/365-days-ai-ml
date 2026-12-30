"""Day 3 - strings and string methods (29 Dec 2026)

Fill in each function yourself. Run this file after each one:
    python day03_strings.py
Goal: all three checks print PASS. Type every line yourself.
"""


def clean_status(text):
    """Return text stripped of surrounding spaces and uppercased.
    clean_status("  pass ") -> "PASS"
    Hint: .strip() and .upper()
    """
    # TODO: return the cleaned status
    clean_strip = text.strip()
    return clean_strip.upper()


def count_failures(log):
    """Count how many times "FAIL" appears in a log string.
    count_failures("PASS FAIL PASS FAIL") -> 2
    Hint: .count()
    """
    # TODO: return the count
    #logs = ["PASS FAIL PASS FAIL"]
    return log.count("FAIL")


def first_word(sentence):
    """Return the first word of a sentence.
    first_word("Payment suite passed") -> "Payment"
    Hint: .split() gives a list of words.
    """
    # TODO: return the first word
    words = sentence.split()
    return words[0]


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} -> got {got!r}, expected {expected!r}")
    return got == expected


if __name__ == "__main__":
    ok = [
        check("clean status", clean_status("  pass "), "PASS"),
        check("count failures", count_failures("PASS FAIL PASS FAIL"), 2),
        check("first word", first_word("Payment suite passed"), "Payment"),
    ]
    print()
    if all(ok):
        print("Day 3 challenge complete. Report tonight: minutes, screen time, commits.")
    else:
        print(f"{sum(ok)}/3 checks passing. Keep going - zero is the only failure.")
