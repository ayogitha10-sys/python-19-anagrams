# Define a function called solve. Its inputs are first, second.
def solve(first, second):
    # Sort both strings into character lists. Equal lists mean equal letters and counts.
    return sorted(first) == sorted(second)


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve('listen', 'silent'))
