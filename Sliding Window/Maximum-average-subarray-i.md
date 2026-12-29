# 643. Maximum Average Subarray I

**Difficulty:** Easy\
**Topic:** Sliding Window

## Problem Statement

You are given an integer array `nums` consisting of $n$ elements, and an integer $k$.

Find a contiguous subarray whose **length is equal to** $k$ that has the maximum average value and return *this value*. Any answer with a calculation error less than $10^{-5}$ will be accepted.

### Examples

**Example 1:**

```text
Input: nums = [1, 12, -5, -6, 50, 3], k = 4
Output: 12.75000
Explanation: Maximum average is (12 - 5 - 6 + 50) / 4 = 51 / 4 = 12.75
```

**Example 2:**

```text
Input: nums = [5], k = 1
Output: 5.00000
```

---

## Solution (Python)

```python
class Solution(object):
    def findMaxAverage(self, nums, k):
        total = sum(nums[:k])
        maximum = total
        for i in range(k, len(nums)):
            total += nums[i] - nums[i-k]
            maximum = max(maximum, total)
        return maximum / float(k)
```

---

## General Explanation

We are given an integer array `nums` and an integer `k`, and we are asked to find the contiguous subarray of length `k` that has the maximum average value.

This solution uses the **sliding window** approach with two variables, `total` and `maximum`:

1. First, calculate the sum of the first `k` elements and store it in both variables.
2. Then, iterate through the remaining elements of the array, adding the new element entering the window (`nums[i]`) and subtracting the element leaving the window (`nums[i-k]`). This allows the window to move forward without recalculating the entire sum again.
3. After each movement, update `maximum` if the current window sum is greater.
4. Finally, divide `maximum` by `k` to get the maximum average.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because we calculate the first window sum once and then iterate through the remaining elements only once.
* **Space Complexity:** $O(1)$, because we only use a few extra variables regardless of the input size.

---

## Edge Cases

* When $k$ is equal to the length of the array.
* When $k = 1$.
* When the array contains only negative numbers.
* When all elements in the array are equal.
* When the maximum average is found in the very first or very last possible window.
