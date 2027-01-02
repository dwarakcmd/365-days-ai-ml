# Day 5: lists
# Complete each TODO, then run: python day05_lists.py
# You are done when all three checks print PASS.


def update_failed(failed):
    """Append 'profile', remove 'search', sort the list, print its length,
    and return the updated list."""
    # TODO: append "profile" to failed
    failed.append("profile")
    # TODO: remove "search" from failed
    failed.remove("search")
    # TODO: sort failed
    failed.sort()
    # TODO: print(len(failed))
    print(len(failed))
    # TODO: return failed
    return failed


def first_two(failed):
    """Return the first two items of failed, using a slice."""
    # TODO: return a slice of the first two items
    return failed[:2]


def only_fails(results):
    """Bonus: loop over results and return a new list containing
    only the items equal to "FAIL"."""
    # TODO: start with an empty list
    fails = []
    # TODO: loop over results and append each "FAIL"
    for result in results:
        if result == "FAIL":
            fails.append(result)
    # TODO: return the new list
    return fails


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} got={got!r} expected={expected!r}")


if __name__ == "__main__":
    check(
        "update_failed",
        update_failed(["login", "payment", "search"]),
        ["login", "payment", "profile"],
    )
    check(
        "first_two",
        first_two(["login", "payment", "profile"]),
        ["login", "payment"],
    )
    check(
        "only_fails",
        only_fails(["PASS", "FAIL", "PASS", "FAIL"]),
        ["FAIL", "FAIL"],
    )
    print("Day 5 challenge complete. Report tonight: minutes, screen time, commits.")
