# Day 7: dictionaries
# Complete each TODO, then run: python day07_dictionaries.py
# You are done when all three checks print PASS.


def print_result(result):
    """Loop over result.items() and print each line as 'key: value'.
    Return result unchanged."""
    # TODO: for key, value in result.items():
    # TODO:     print(f"{key}: {value}")
    # TODO: return result
    return None


def update_result(result):
    """Change status to 'PASS', add retries = 1, and read the owner
    safely with .get('owner', 'unassigned').
    Return a tuple: (result, owner)."""
    # TODO: result["status"] = "PASS"
    # TODO: result["retries"] = 1
    # TODO: owner = result.get("owner", "unassigned")
    # TODO: return (result, owner)
    return None


def count_statuses(results):
    """Capstone: count how many results have status PASS and how many FAIL.
    Return a dict like {"PASS": 3, "FAIL": 2}."""
    # TODO: start with counts = {"PASS": 0, "FAIL": 0}
    # TODO: loop over results and add 1 to counts[result["status"]]
    # TODO: return counts
    return None


def check(name, got, expected):
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}: {name} got={got!r} expected={expected!r}")


if __name__ == "__main__":
    sample = {"test": "login", "status": "FAIL", "browser": "chrome"}
    check("print_result", print_result(dict(sample)), sample)
    check(
        "update_result",
        update_result(dict(sample)),
        (
            {"test": "login", "status": "PASS", "browser": "chrome", "retries": 1},
            "unassigned",
        ),
    )
    check(
        "count_statuses",
        count_statuses(
            [
                {"test": "login", "status": "PASS"},
                {"test": "payment", "status": "FAIL"},
                {"test": "search", "status": "PASS"},
                {"test": "profile", "status": "FAIL"},
                {"test": "logout", "status": "PASS"},
            ]
        ),
        {"PASS": 3, "FAIL": 2},
    )
    print("Day 7 challenge complete. Report tonight: minutes, screen time, commits.")
