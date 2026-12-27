# 19 · Anagrams

Check whether two strings contain exactly the same characters with the same counts.

## Worked example

```python
solve('listen', 'silent')
```

The function returns `True`.

Both words sort to eilnst. Sorting keeps repeated letters, so aab and abb still differ.

## Walk through the code

[solution.py](solution.py) explains each step in a comment. The example at the bottom runs when you start the file.

```python
# Define a function called solve. Its inputs are first, second.
def solve(first, second):
    # Sort both strings into character lists. Equal lists mean equal letters and counts.
    return sorted(first) == sorted(second)


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve('listen', 'silent'))
```

## Try it yourself

1. What will `solve('aab', 'abb')` return?
2. Why would comparing sets fail on the second example?

<details>
<summary>Check your answers</summary>

1. `False`
2. Both sets contain a and b, but the counts differ.

</details>

## Run locally

Open a terminal in this folder with Python 3 installed. No extra packages are needed.

```bash
python solution.py
python test_solution.py
```

The first command prints `True`. The second runs [three checks](test_solution.py). In Jupyter, paste the solution into one cell and press **Shift + Enter**. Change the final example to test another input.
