# Day 5 Q&A: lists

Answer in your own words. No answers are provided in this starter.

## Q1. Indexing

For `failed = ["login", "payment", "search"]`, what are `failed[0]`, `failed[2]`, and `failed[-1]`? What happens if you ask for `failed[3]`?

Answer:
failed[0] -> returns login
failed[2] -> returns search
failed[-1] -> returns search
failed[3] -> returns nothing and shows index error because the list does not contains 3rd index

## Q2. append vs extend

What is the difference between `append` and `extend`? Starting from `failed = ["login"]`, what does the list contain after `failed.append(["payment", "search"])`, and what would it contain after `failed.extend(["payment", "search"])` instead?

Answer:
append would include the payment and search after login -> failed = ["login",["payment","search"]] -> add arguments in a single element
extend would add each element individually in a list -> failed = ["login","payment","search"]

## Q3. remove vs pop

What is the difference between `remove(x)` and `pop(i)`? What does each one return, and what happens if the value or index does not exist?

Answer:
In a list if it finds the first matching word that will be removed in remove(x) -> This returns None
In a list based on index the value will be removed and returns the removed item while printing -> this is pop(i)

missing value -> ValueError
bad pop index -> index error

## Q4. Slicing

For `failed = ["login", "payment", "profile", "search"]`, what do `failed[:2]`, `failed[1:3]`, and `failed[2:]` return? Does slicing change the original list?

Answer:
failed[:2] -> login and payment
failed [1:3] -> payment and profile
failed[2:] -> profile and search
slicing does not change the original list -> it creates and return a brand new list

## Q5. sort vs sorted

What is the difference between `failed.sort()` and `sorted(failed)`? Which one changes the original list, and what does each one return?

Answer:
failed.sort() sorts the original list in place and returns None, whereas sorted(failed) leaves the original list untouched and returns a brand-new sorted list.

## Q6. Stretch: filtering with a loop

Write a function `only_fails(results)` that loops over a list such as `["PASS", "FAIL", "PASS", "FAIL"]` and returns a new list containing only the `"FAIL"` items. State the input, your code, and the expected output for that example.

Answer:
def only_fails(results):
    fails = []
    for result in results:
        if result == "FAIL":
            fails.append(result)
    return fails

print(only_fails(["PASS", "FAIL", "PASS", "FAIL"]))

## End-of-day report

- Minutes used: 30 / 60
- IG + YT screen time (cap 30): 1 hr 28 min / 30
- Q&A done: 6 / 6
- Git commits: committed
