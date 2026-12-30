# 1004. Max Consecutive Ones III

**Difficulty:** Medium\
**Topic:** Sliding Window

## Problem Statement

Given a binary array `nums` and an integer `k`, return *the maximum number of consecutive* `1`'s *in the array if you can flip at most* `k` `0`'s.

### Examples

**Example 1:**

```text
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers (the last 0 and the 0 at index 5) were flipped from 0 to 1. The longest subarray has length 6.
```

**Example 2:**

```text
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
The longest subarray of consecutive 1s after flipping at most 3 zeros has length 10.
```

---

## Solution (Python)

```python
class Solution(object):
    def longestOnes(self, nums, k):
        left = 0
        zeros = 0
        maximum = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            maximum = max(maximum, right - left + 1)
        return maximum
```

---

## General Explanation

We are given a binary array `nums` and an integer `k`, and we are asked to find the longest consecutive sequence of ones after flipping at most `k` zeros.

This solution uses the **sliding window** approach with three variables: `left`, `right`, and `zeros`:

1. The variable `left` represents the beginning of the window, while `right` expands through the array.
2. The variable `zeros` keeps track of the number of zeros inside the current window.
3. Whenever a zero is encountered at `nums[right]`, increment `zeros` by `1`.
4. If the number of zeros becomes greater than `k`, shrink the window by moving `left` forward (decrementing `zeros` whenever `nums[left]` is `0`) until the window contains at most `k` zeros again.
5. When the window is valid, calculate its length using `right - left + 1` and update `maximum` if the current window is longer.
6. Finally, return `maximum`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because the `right` pointer moves through the array once and the `left` pointer also moves through the array at most once.
* **Space Complexity:** $O(1)$, because we only use a few extra variables regardless of the input size.

---

## Edge Cases

* An array containing only zeros.
* An array containing only ones.
* When $k = 0$.
* When $k$ is equal to or greater than the total number of zeros in the array.
