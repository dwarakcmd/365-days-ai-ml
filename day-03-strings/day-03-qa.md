# Day 3 Q&A — strings and string methods (29 Dec 2026)

Write your answers below each question, in your own words and code.
Type them yourself. Wrong answers you fix teach more than copied right ones.

---

## Q1. Indexing
What does `"Payment"[0]` give? What does `"Payment"[-1]` give? Why?

**Your answer:**


## Q2. Slicing
What does `"Payment"[0:3]` give? Why does it stop before index 3?
What does `"Payment"[3:]` give?

**Your answer:**


## Q3. Strings are immutable
This code crashes. Why? Fix it.

```python
status = "pass"
status[0] = "P"
print(status)
```

**Your answer:**


## Q4. split and join
Write code that turns `"login, payment, search"` into a list of 3 test names
with no spaces. Then join them back with `" | "`.
Expected final output: `login | payment | search`

**Your code:**


## Q5. in operator
What does `"FAIL" in "PASS FAIL PASS"` return, and what type is it?
Write code that prints "Suite has failures" only if "FAIL" is in a log string.

**Your answer:**


## Q6. QA log cleaning (stretch)
A log line is `"  [ERROR] payment timeout  "`. Write code to:
1. strip the spaces, 2. check if it starts with "[ERROR]",
3. replace "timeout" with "TIMEOUT".
Print the final line.

**Your code:**


---

## End-of-day report
- Minutes studied: ___ / 60
- Instagram + YouTube minutes: ___ / 30
- Q&A done: ___ / 6
- Git commits: ___
