# Day 4 Q&A — conditionals (30 Dec 2026)

Write answers in your own words and code. Type them yourself.

---

## Q1. if vs elif
Why must grade checks go highest-first (>=90 before >=75)?
What wrong grade does 95 get if >=50 is checked first?

**Your answer:**


## Q2. and / or / not
What do these return, and why?
`True and False`, `True or False`, `not True`, `(5 > 3) and (2 > 4)`

**Your answer:**


## Q3. Bug hunt
This always prints "Release" even with failures. Why? Fix it.

```python
failed = 3
if failed = 0:
    print("Release")
else:
    print("Hold")
```

**Your answer:**


## Q4. Nested conditions
Write code: if pass_percent >= 90 and critical_failed == 0 print "Release",
elif pass_percent >= 75 print "Release with warning", else print "Hold".
Test with pass_percent=84, critical_failed=0.

**Your code:**


## Q5. Truthy / falsy
Which are falsy: 0, 1, "", "FAIL", [], [0], None? Why does `if []:` not run?

**Your answer:**


## Q6. QA gate (stretch)
Write a function release_decision(passed, total, critical_failed) returning
"RELEASE", "WARNING" or "HOLD" using pass percent and critical failures.
Define your own thresholds and state them.

**Your code:**


---

## End-of-day report
- Minutes studied: ___ / 60
- Instagram + YouTube minutes: ___ / 30
- Q&A done: ___ / 6
- Git commits: ___
