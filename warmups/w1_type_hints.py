# --- is_leap_year ---

# Checks whether value is a leap year.
# year: int -> it expects a whole number
# -> it returns True or False

import re
from collections import Counter

import random

def is_leap_year(year: int)-> bool:
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 ==0:
        return True
    return False


# ---Tests---
for year in [1900, 2000, 2024, 2100]:
    print(year, is_leap_year(year))






# --- most_common_word ---

# Returns the most common word in a sentence.
# Returns None if there are no words (punctuation, empty string or whitespace).


def most_common_word(sentence: str) -> str | None:
    if not isinstance(sentence, str):
        raise TypeError("Sentence must be a string.")
    if sentence.strip() == "":
        return None
    
# Remove apostrophes first so contractions stay whole; other punctuation become a space so words don't fuse. 
    no_apostrophes = re.sub(r"['’]", "", sentence.lower())
    cleaned = re.sub(r"[^\w\s]", " ", no_apostrophes)

    words = cleaned.split()

    if not words:
        return None

    counts = Counter(words)

    max_counts = max(counts.values())
    for word in words:
        if counts[word] == max_counts:
            return word
    return None

tests = [
    "What and what am I doing today?",
    "The cat, the dog, the cat, and the mouse are friends.",
    "apple, banana, grapes",
    "",
    "!!! ???",
    "end.start",
    "don't stop, don't"
]
for t in tests:
    print(repr(t), "->", most_common_word(t))





# --- merge_two_sorted_lists ---

# Merges two already-sorted lists into one sorted list.


def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    """Merge two already-sorted lists into one new sorted list."""
    result = []
    i = 0   # position in a
    j = 0   # position in b

    # Compare the front of each list and take the smaller one.
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1

    # One list ran out. The rest of the other is already sorted, so add it as is.
    result.extend(a[i:])
    result.extend(b[j:])
    return result


# ---------- Tests ----------
assert merge_sorted([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
assert merge_sorted([1, 2, 3], [4, 5, 6, 7, 8]) == [1, 2, 3, 4, 5, 6, 7, 8]      # different lengths
assert merge_sorted([10, 20, 30, 40], [5]) == [5, 10, 20, 30, 40]
assert merge_sorted([], [1, 2, 3]) == [1, 2, 3]                                   # empty first
assert merge_sorted([1, 2, 3], []) == [1, 2, 3]                                   # empty second
assert merge_sorted([], []) == []                                                 # both empty
assert merge_sorted([1, 2, 2, 3], [2, 2, 4]) == [1, 2, 2, 2, 2, 3, 4]             # duplicates
assert merge_sorted([-5, -1, 0], [-3, 2]) == [-5, -3, -1, 0, 2]                   # negatives

# The inputs must not be changed.
x, y = [1, 4], [2, 3]
merge_sorted(x, y)
assert x == [1, 4] and y == [2, 3]

# Many random tests, checked against Python's own sorting (ONLY used here, to check the answer).
for _ in range(1000):
    a = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 10)))
    b = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 10)))
    assert merge_sorted(a, b) == sorted(a + b), (a, b)

print("All tests passed")
print(merge_sorted([1, 4, 9], [2, 3, 10, 11]))