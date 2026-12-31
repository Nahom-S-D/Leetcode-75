# 1207. Unique Number of Occurrences

**Difficulty:** Easy\
**Topic:** Hash Map / Hash Set

## Problem Statement

Given an array of integers `arr`, return `true` if the number of occurrences of each value in the array is **unique** or `false` otherwise.

### Examples

**Example 1:**

```text
Input: arr = [1,2,2,1,1,3]
Output: true
Explanation: The value 1 has 3 occurrences, 2 has 2 and 3 has 1. No two values have the same number of occurrences.
```

**Example 2:**

```text
Input: arr = [1,2]
Output: false
```

---

## Solution (Python)

```python
class Solution(object):
    def uniqueOccurrences(self, arr):
        count = {}
        for num in arr:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        occurrences = list(count.values())
        return len(occurrences) == len(set(occurrences))
```

---

## General Explanation

We are given an integer array `arr`, and we are asked to determine whether the frequency of every number is unique.

This solution uses the **hash map and hash set** approach with a dictionary called `count`:

1. Create an empty dictionary `count` to store each number and how many times it appears in the array.
2. Use a `for` loop to go through every number `num` in `arr`:
   * If `num` already exists in `count`, increase its count by `1`.
   * Otherwise, add it to `count` with an initial value of `1`.
3. After counting all the numbers, use `count.values()` to get all the frequencies and convert them into a list called `occurrences`.
4. Convert `occurrences` into a set using `set()`. Since sets automatically remove duplicate values, compare `len(occurrences)` with `len(set(occurrences))`.
5. If both lengths are equal, every frequency is unique, so return `True`; otherwise, return `False`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$ on average, because we iterate through the array once to count the occurrences, and then compare the frequencies using a set.
* **Space Complexity:** $O(n)$, because the dictionary and set may store up to $n$ distinct elements or frequencies.

---

## Edge Cases

* An array containing only one element.
* An array where every number appears exactly once.
* An array where two or more numbers have the same frequency.
* An array containing only one distinct number.
* An array containing negative numbers.
