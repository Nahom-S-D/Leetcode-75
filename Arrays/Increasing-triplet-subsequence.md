# 334. Increasing Triplet Subsequence

**Difficulty:** Medium\
**Topics:** Array, Greedy\
**LeetCode Study Plan:** LeetCode 75

---

## Problem Description

Given an integer array `nums`, return `true` if there exists a triple of indices `(i, j, k)` such that `i < j < k` and `nums[i] < nums[j] < nums[k]`. If no such indices exist, return `false`.

---

## Approach & Explanation (Greedy)

I used a greedy algorithm with two tracking variables, `first` and `second`:

1. **Initialization:** Both `first` and `second` are initialized to infinity (`float('inf')`) so that any number in the array can replace them.
2. **Iteration:** As we iterate through each number `num` in `nums`:
   * If `num <= first`, update `first = num` (we found a new smallest value so far).
   * Else if `num <= second`, update `second = num` (we found a number greater than `first` but smaller than or equal to `second`).
   * Else (`num > second`), return `True` immediately because we have found a number strictly greater than both `first` and `second`, confirming an increasing triplet exists.
3. **Fallback:** If the loop finishes without finding a third increasing number, return `False`.

*(Note: Aid from external sources was used for this question to understand the concept and the greedy algorithm. The solution was then implemented independently after understanding the approach.)*

---

## Solution Code (Python)

```python
class Solution:
    def increasingTriplet(self, nums):
        first = float('inf')
        second = float('inf')
        
        for num in nums:
            if num <= first:
                first = num
            elif num <= second:
                second = num
            else:
                return True
                
        return False
```

---

## Performance

* **Status:** Accepted (89 / 89 testcases passed)
* **Runtime:** `22 ms` (Beats **87.87%**)
* **Memory:** `24.40 MB` (Beats **63.92%**)

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  We iterate through the `nums` array only once.
* **Space Complexity:** $O(1)$\
  We only use two extra variables (`first` and `second`) regardless of the size of the input array.

---

## Edge Cases Considered

* Array contains **fewer than three elements**.
* All numbers in the array are **equal**.
* The increasing sequence appears at the **very end** of the array.
* Array contains **repeated numbers** that do not form a strictly increasing triplet.
