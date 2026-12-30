# 1493. Longest Subarray of 1's After Deleting One Element

**Difficulty:** Medium\
**Topic:** Sliding Window

## Submission Result

* **Status:** Accepted (87 / 87 testcases passed)
* **Runtime:** 102 ms (Beats 31.79%)
* **Memory:** 17.68 MB (Beats 7.32%)

---

## Solution (Python)

```python
class Solution(object):
    def longestSubarray(self, nums):
        left = 0
        zeros = 0
        maximum = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            maximum = max(maximum, right - left)
        return maximum
```

---

## General Explanation

We are given a binary array `nums` and asked to find the longest subarray containing only ones after deleting exactly one element.

This solution uses the **sliding window** approach with three variables: `left`, `right`, and `zeros`:

1. The variable `left` represents the beginning of the window, while `right` moves through the array using a `for` loop.
2. The variable `zeros` tracks the number of zeros inside the current window.
3. Whenever a zero is found at `nums[right]`, increment `zeros` by `1`.
4. If the number of zeros becomes greater than `1`, move `left` forward (decrementing `zeros` whenever `nums[left]` is `0`) until the window contains at most one zero again.
5. After each movement, calculate the window length and update `maximum` if a longer subarray is found. Note that we use `right - left` instead of `right - left + 1` because we must delete exactly one element from the window.
6. Finally, return `maximum`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because both pointers move through the array at most once.
* **Space Complexity:** $O(1)$, because we only use a few extra variables regardless of the input size.

---

## Edge Cases

* An array containing only ones.
* An array containing only zeros.
* An array with exactly one zero.
* An array with multiple consecutive zeros.
* An array containing a single element.
