# 1732. Find the Highest Altitude

**Difficulty:** Easy\
**Topic:** Prefix Sum

## Submission Result

* **Status:** Accepted (80 / 80 testcases passed)
* **Runtime:** 0 ms (Beats 100.00%)
* **Memory:** 12.17 MB (Beats 50.29%)

---

## Solution (Python)

```python
class Solution(object):
    def largestAltitude(self, gain):
        current = 0
        highest = 0
        for i in gain:
            current += i
            highest = max(highest, current)
        return highest
```

---

## General Explanation

We are given an integer array `gain` representing the net altitude change between consecutive points, and we are asked to find the highest altitude reached during the journey.

This solution uses the **running sum (prefix sum)** approach with two variables, `current` and `highest`:

1. Initialize both `current` and `highest` to `0` because the starting altitude is `0`.
2. Iterate through the `gain` array and add each element to `current` to calculate the altitude at the next point.
3. After each addition, update `highest` if the current altitude is greater.
4. Finally, return `highest`, which represents the highest altitude reached during the journey.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because we iterate through the array only once.
* **Space Complexity:** $O(1)$, because we only use two variables regardless of the input size.

---

## Edge Cases

* An array containing only negative numbers.
* An array containing only positive numbers.
* An array where all altitude changes are zero.
* An array where the highest altitude is the starting altitude of `0`.
* An array where the highest altitude occurs at the final point.
