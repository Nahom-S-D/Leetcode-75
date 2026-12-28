# 238. Product of Array Except Self

**Difficulty:** Medium\
**Topics:** Arrays, Prefix Sum\
**LeetCode Study Plan:** LeetCode 75

---

## Problem Description

Given an integer array `nums`, return an array `answer` such that `answer[i]` is equal to the product of all the elements of `nums` except `nums[i]`.

* The product of any prefix or suffix of `nums` is **guaranteed** to fit in a **32-bit** integer.
* You must write an algorithm without using the division operation.

---

## Approach & Explanation (Brute Force)

I used a nested loop approach to calculate the product for each position without using division:

1. **Outer Loop:** Selects the index `i` for which we want to calculate the product.
2. **Inner Loop:** Iterates through the entire array using index `j` and multiplies all the numbers together.
3. **Skip Current Element:** The condition `if i != j:` ensures that we skip multiplying the number at the current index `i`.
4. **Store Result:** Appends the computed `product` to the `answer` list.

*(Note: While this passes the sample test cases, LeetCode 238 specifies an $O(n)$ follow-up requirement to avoid Time Limit Exceeded on large inputs. A prefix/suffix product pass is the optimal way to achieve $O(n)$ time.)*

---

## Solution Code (Python)

```python
class Solution(object):
    def productExceptSelf(self, nums):
        answer = []
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if i != j:
                    product *= nums[j]
            answer.append(product)
        return answer
```

---

## Status

* **Sample Test Cases:** Accepted (`0 ms` runtime on sample cases)
* **Submission Status:** Attempted (Note: $O(n^2)$ approaches may hit Time Limit Exceeded on larger hidden test cases)

---

## Complexity Analysis

* **Time Complexity:** $O(n^2)$\
  We use two nested loops that each iterate through the entire array of length $n$. For every element, we traverse the whole array to compute its product.
* **Space Complexity:** $O(n)$\
  We create an `answer` list to store the resulting product for each element in the original array.

---

## Edge Cases Considered

* Array contains only **one element**.
* Array contains **zeros** (one or multiple).
* Array contains **negative numbers**.
* Array contains **repeated numbers**.
