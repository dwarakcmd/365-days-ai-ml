# Day 6: tuples and sets
# Complete each TODO, then run: python day06_tuples_sets.py
# You are done when all three checks print PASS.


def unique_browsers(browsers):
    """Return a set of the unique browsers, and print how many there are."""
    # TODO: convert browsers to a set
    browsers = set(browsers)
    # TODO: print(len(...)) - expected 3 for the check below
    print(len(browsers))
    # TODO: return the set
    return browsers


def make_config():
    """Return the fixed config as a tuple: ("staging", 3, True).

    Then try, in a comment below your code, to explain what happens if
    you run: config[0] = "prod"   (do not leave that line uncommented)
    """
    # TODO: create config = ("staging", 3, True)
    config = ("staging",3,True)
    # TODO: return config
    return config
    # TODO (comment): what error does config[0] = "prod" raise, and why?
    #config[0] -> returns type error because tuples cannot take assignments and are not editable


def compare_suites(smoke, regression):
    """Bonus: return (in_both, only_in_smoke) as sets.

    in_both = tests that are in smoke AND regression (intersection)
    only_in_smoke = tests that are in smoke but NOT regression (difference)
    """
    # TODO: in_both = smoke & regression  (or smoke.intersection(regression))
    in_both = smoke & regression or smoke.intersection(regression)
    # TODO: only_in_smoke = smoke - regression  (or smoke.difference(regression))
    only_in_smoke = smoke - regression or smoke.difference(regression)
    # TODO: return (in_both, only_in_smoke)
    return (in_both, only_in_smoke)


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} got={got!r} expected={expected!r}")


if __name__ == "__main__":
    check(
        "unique_browsers",
        unique_browsers(["chrome", "chrome", "firefox", "safari", "chrome"]),
        {"chrome", "firefox", "safari"},
    )
    check("make_config", make_config(), ("staging", 3, True))
    check(
        "compare_suites",
        compare_suites(
            {"login", "payment", "search"},
            {"payment", "search", "profile"},
        ),
        ({"payment", "search"}, {"login"}),
    )
    print("Day 6 challenge complete. Report tonight: minutes, screen time, commits.")
