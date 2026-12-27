# Week 1 — Days 1 to 7
27 Dec 2026 to 2 Jan 2027 · 60 minutes a day (20-minute floor on a bad day, never zero) · Instagram + YouTube 30 minutes total, only after study

I checked your tracker: Day 1 had a specific challenge, but Days 2–7 were the same generic template with only the topic name changed. So here is a specific, QA-flavoured challenge for every day this week. Type every line yourself. Report each night: minutes, screen time, Git commits.

## Day 1 — Sun 27 Dec · for and while loops
- [ ] Print 1–10 with a `for` loop, then again with a `while` loop.
- [ ] Count PASS and FAIL in `["PASS", "FAIL", "PASS", "PASS", "FAIL"]` — expected: PASS 3, FAIL 2.
- [ ] Bonus: a retry loop that tries a flaky test up to 3 times and stops early on PASS.
- Q&A: What happens if you forget to increase the counter inside a `while` loop? When do you choose `for` over `while`?

Starter file: `day01_loops.py` — fill in the three functions, run it, make all three checks PASS.

## Day 2 — Mon 28 Dec · variables, data types, input and print
- [ ] Build a test report card: `suite = "Login"`, `total = 50`, `passed = 42`. Compute `failed` and `pass_percent`, print one f-string line: `Login: 42/50 passed (84.0%), 8 failed`.
- [ ] Print `type()` of each variable and say in a comment which are `str`, `int`, `float`.
- [ ] Bonus: ask with `input()` for passed and total, convert with `int()`, recompute. What error do you get if you forget `int()`?
- Q&A: Why does `"5" + "5"` give `"55"` but `5 + 5` gives `10`?

## Day 3 — Tue 29 Dec · strings and string methods
- [ ] Clean a messy test name: `"  login_test  "` → strip it, replace `_` with a space, title-case it. Expected: `Login Test`.
- [ ] Count how many times `FAIL` appears in `"PASS FAIL PASS FAIL FAIL"` — expected: 3.
- [ ] Split `"TC01,PASS,120ms"` on commas and print each part on its own line.
- Q&A: Do string methods change the original string, or return a new one? Prove it with code.

## Day 4 — Wed 30 Dec · conditionals: if, elif, else
- [ ] Grade a pass percentage: 90+ `Excellent`, 75–89 `Good`, 50–74 `Needs work`, below 50 `Critical`. Test it with 95, 80, 60 and 40.
- [ ] Boundary check: run it with exactly 90 and exactly 89. Which branch runs, and is that what you intended?
- [ ] Bonus: route a bug by severity — `P1` → "Fix now", `P2` → "This sprint", anything else → "Backlog".
- Q&A: Why does the order of `elif` branches matter? What breaks if you check `>= 50` first?

## Day 5 — Thu 31 Dec · lists and list methods
- [ ] Start with `failed = ["login", "payment", "search"]`. Append `"profile"`, remove `"search"`, sort the list, print it with its length.
- [ ] Print only the first 2 failed tests using a slice.
- [ ] Bonus: from `["PASS", "FAIL", "PASS", "FAIL", "FAIL"]`, build a new list containing only the FAILs, using a loop.
- Q&A: What is the difference between `append()` and `extend()`? Show both.

## Day 6 — Fri 1 Jan · tuples and sets
- [ ] From `["chrome", "firefox", "chrome", "safari", "firefox"]`, get the unique browsers with a set. Expected: 3 browsers.
- [ ] Make a config tuple `("staging", 3, True)` and try to change its first item. Read the error, then write in a comment why tuples refuse.
- [ ] Bonus: smoke tests `{"login", "payment", "search"}`, regression tests `{"payment", "profile", "search"}` — print the tests in both, and the tests only in smoke.
- Q&A: When would you store test data in a tuple instead of a list?

## Day 7 — Sat 2 Jan · dictionaries
- [ ] Make `result = {"test": "login", "status": "FAIL", "duration_ms": 120}`. Print each key and value with a loop over `.items()`.
- [ ] Change the status to `"PASS"` after a rerun, add a `"retries": 1` key, and use `.get("owner", "unassigned")` for a key that does not exist.
- [ ] Week capstone: given a list of 5 result dictionaries with statuses, count how many PASS and how many FAIL. This uses loops, conditionals, lists and dictionaries together — your whole week in one script.
- Q&A: Why does `result["owner"]` crash but `result.get("owner")` does not?

## The week in one line each
- Sun 27: Day 1 loops — first square on the grid, report tonight.
- Mon 28 – Fri 1: one topic a day, 60 minutes, report at the 9 PM check-in.
- Sat 2: dictionaries + capstone, then look at your 7-day grid — 7 lit squares is the goal.
- Sun 3 Jan: weekly money summary in the morning (already set). Tue 5 Jan: rent money returns and goes to the house owner — LIC stays deferred to 25 Jan salary, as already noted.
