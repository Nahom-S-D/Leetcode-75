# 724. Find Pivot Index

**Difficulty:** Easy\
**Topic:** Prefix Sum

## Problem Statement

Given an array of integers `nums`, calculate the **pivot index** of this array.

The **pivot index** is the index where the sum of all the numbers **strictly** to the left of the index is equal to the sum of all the numbers **strictly** to the index's right.

If the index is on the left edge of the array, then the left sum is `0` because there are no elements to the left. This also applies to the right edge of the array.

Return *the **leftmost pivot index***. If no such index exists, return `-1`.

### Example

**Example 1:**

```text
Input: nums = [1,7,3,6,5,6]
Output: 3
Explanation:
The pivot index is 3.
Left sum = nums[0] + nums[1] + nums[2] = 1 + 7 + 3 = 11
Right sum = nums[4] + nums[5] = 5 + 6 = 11
```

---

## Solution (Python)

```python
class Solution(object):
    def pivotIndex(self, nums):
        total = sum(nums)
        left = 0
        for i in range(len(nums)):
            right = total - left - nums[i]
            if left == right:
                return i
            left += nums[i]
        return -1
```

---

## General Explanation

We are given an array of integers `nums` and asked to find the pivot index of the array, where the sum of the numbers strictly to the left of the index is equal to the sum of the numbers strictly to the right.

1. First, calculate the sum of all elements in the array using `sum(nums)` and store it in the variable `total`.
2. Create a variable called `left` and initialize it to `0` because, at the beginning, there are no elements to the left of the first index.
3. Next, use a `for` loop to iterate through each index `i` of the array:
   * Calculate the sum of the elements on its right by subtracting `left` and the current element (`nums[i]`) from `total`, storing it in `right`.
   * Compare `left` and `right`. If they are equal, we have found the pivot index, so immediately return `i`.
   * If they are not equal, add `nums[i]` to `left` because it will become part of the left side when moving to the next index.
4. Repeat these steps until the end of the array. If the loop finishes without finding a pivot index, return `-1`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because we calculate the total sum once ($O(n)$) and then iterate through the array only once using the loop.
* **Space Complexity:** $O(1)$, because we only use a few variables and the extra space remains constant.

---

## Edge Cases

* An array containing a single element.
* An array where the pivot index is at the beginning (index `0`).
* An array where the pivot index is at the end.
* An array where no pivot index exists (returns `-1`).
* An array where all elements are zero.
