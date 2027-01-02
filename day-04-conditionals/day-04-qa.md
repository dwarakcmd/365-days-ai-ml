# Day 4 Q&A — conditionals (30 Dec 2026)

Write answers in your own words and code. Type them yourself.

---

## Q1. if vs elif
Why must grade checks go highest-first (>=90 before >=75)?
What wrong grade does 95 get if >=50 is checked first?

**Your answer:**
highest grade will be checked first because python executes the first matching if/elif block
so check must go highest-first
What wrong grade does 95 get if >=50 is checked first? -> This immediately returns C - which is a wrong grade -> This checks if 95>=50 -> True

## Q2. and / or / not
What do these return, and why?
`True and False`, `True or False`, `not True`, `(5 > 3) and (2 > 4)`

**Your answer:**
True and False = False -> Because in AND conditions if one is False and then it will be False
True or False -> True -> Because in OR conditions if one is True then it will be True
not True -> False -> It reverses
5>3 - True because 5 is greater
2>4 - false because 2 is smaller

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
We should use "==" operator, in python = will lead to syntax error and prints nothing

failed = 3
if failed == 0:
    print("Release")
else:
    print("Hold")

## Q4. Nested conditions
Write code: if pass_percent >= 90 and critical_failed == 0 print "Release",
elif pass_percent >= 75 print "Release with warning", else print "Hold".
Test with pass_percent=84, critical_failed=0.

**Your code:**
def(pass_percent,critical_failed):
    if pass_percent >=90 and critical_failed == 0:
        print("Release")
    elif pass_percent >=75:
        print("Release with warning")
    else:
        print("Hold")

grade(84,0)        

## Q5. Truthy / falsy
Which are falsy: 0, 1, "", "FAIL", [], [0], None? Why does `if []:` not run?

**Your answer:**
Falsy values are: 0, "",[],None
Truthy values are: 1, "FAIL", [0]
if[]: -> is an empty list which gives false

## Q6. QA gate (stretch)
Write a function release_decision(passed, total, critical_failed) returning
"RELEASE", "WARNING" or "HOLD" using pass percent and critical failures.
Define your own thresholds and state them.

**Your code:**
def release_decision(passed, total, critical_failed):
    if total == 0:
        return "HOLD"
    
    pass_percent = (passed/total) * 100

    if critical_failed > 0:
        return "HOLD"
    elif pass_percent >= 90:
        return "RELEASE"
    elif pass_percent >= 75:
        return "WARNING"
    else:
        return "HOLD"   

print(release_decision(95, 100, 0))  # RELEASE
print(release_decision(80, 100, 0))  # WARNING
print(release_decision(60, 100, 0))  # HOLD
print(release_decision(98, 100, 1))  # HOLDprint(release_decision(95, 100, 0))  # RELEASE
print(release_decision(80, 100, 0))  # WARNING
print(release_decision(60, 100, 0))  # HOLD
print(release_decision(98, 100, 1))  # HOLD

---

## End-of-day report
- Minutes studied: 60 / 60
- Instagram + YouTube minutes: 1hr 28 min / 30
- Q&A done: 6 / 6
- Git commits: comitted
