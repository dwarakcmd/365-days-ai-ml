# Day 3 Q&A — strings and string methods (29 Dec 2026)

Write your answers below each question, in your own words and code.
Type them yourself. Wrong answers you fix teach more than copied right ones.

---

## Q1. Indexing
What does `"Payment"[0]` give? What does `"Payment"[-1]` give? Why?

**Your answer:**
Payment[0] -> gives first number in the list
Payment[-1] -> gives last number in the list

## Q2. Slicing
What does `"Payment"[0:3]` give? Why does it stop before index 3?
What does `"Payment"[3:]` give?

**Your answer:**
Payment[0:3] -> gives from first number to 3rd number when started from 0 - basically 0,1,2 index value will be printed
Payment[3:] -> starts from 3rd index and goes till end of the list

## Q3. Strings are immutable
This code crashes. Why? Fix it.

```python
status = "pass"
status[0] = "P"
print(status)
```

**Your answer:**
string does not support item assignment

status = "pass"
status = "P" + status[1:]
print(status)

or we can use .capitalize() as well
status = status.capitalize()

## Q4. split and join
Write code that turns `"login, payment, search"` into a list of 3 test names
with no spaces. Then join them back with `" | "`.
Expected final output: `login | payment | search`

**Your code:**
clean_name=[]
text = "login, payment, search"
#print(text.split("|"))
print(" | ".join(clean_name))

## Q5. in operator
What does `"FAIL" in "PASS FAIL PASS"` return, and what type is it?
Write code that prints "Suite has failures" only if "FAIL" is in a log string.

**Your answer:**
log = "PASS FAIL PASS"

if "FAIL" in log:
    print("Suite has failures")

## Q6. QA log cleaning (stretch)
A log line is `"  [ERROR] payment timeout  "`. Write code to:
1. strip the spaces, 2. check if it starts with "[ERROR]",
3. replace "timeout" with "TIMEOUT".
Print the final line.

**Your code:**
log_line = "  [ERROR] payment timeout  "
clean_log_line = log_line.strip()

if clean_log_line.startswith("[ERROR]"):
    clean_log_line = clean_log_line.replace("timeout","TIMEOUT")

print(clean_log_line)


---

## End-of-day report
- Minutes studied: 30 / 60
- Instagram + YouTube minutes: 40 / 30
- Q&A done: 6 / 6
- Git commits: commited
