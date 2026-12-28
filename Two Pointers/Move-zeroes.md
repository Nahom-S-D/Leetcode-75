# 283. Move Zeroes

**Difficulty:** Easy\
**Topics:** Array, Two Pointers\
**LeetCode Study Plan:** LeetCode 75

---

## Problem Description

Given an integer array `nums`, move all `0`'s to the end of it while maintaining the relative order of the non-zero elements.

**Note:** You must do this **in-place** without making a copy of the array.

---

## Approach & Explanation (Two Pointers)

I used a two-pointer approach with variables `i` and `j`:

1. **Iterate:** Pointer `j` iterates through the entire array from start to end, while pointer `i` keeps track of the position where the next non-zero element should be placed.
2. **Swap Non-Zero Elements:** Whenever `nums[j] != 0`, swap `nums[i]` and `nums[j]`, then increment `i` by `1`.
3. **Result:** This pushes all non-zero elements toward the beginning of the array and moves all zeros toward the end. Because we swap elements in order as we encounter them, the relative order of the non-zero elements is preserved.

---

## Solution Code (Python)

```python
class Solution(object):
    def moveZeroes(self, nums):
        i = 0
        for j in range(len(nums)):
            if nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
```

---

## Performance

* **Sample Test Cases:** Accepted (`0 ms` runtime on sample cases)

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  We iterate through the `nums` array only once with the pointer `j`.
* **Space Complexity:** $O(1)$\
  We modify the original array in-place without allocating any extra space.

---

## Edge Cases Considered

* Array contains **no zeros**.
* Array contains **only zeros**.
* Array contains only **one element**.
* Zeros appear at the **beginning** or **end** of the array.
