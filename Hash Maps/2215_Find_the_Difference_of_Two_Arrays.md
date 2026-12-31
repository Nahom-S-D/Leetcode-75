# LeetCode 2215 -- Find the Difference of Two Arrays

## Python Solution

``` python
class Solution(object):
    def findDifference(self, nums1, nums2):
        set1 = set(nums1)
        set2 = set(nums2)

        answer1 = []
        answer2 = []

        for num in set1:
            if num not in set2:
                answer1.append(num)

        for num in set2:
            if num not in set1:
                answer2.append(num)

        return [answer1, answer2]
```

## General Explanation

We are given two integer arrays, `nums1` and `nums2`, and we are asked
to find the distinct numbers that exist in one array but not in the
other. We used the **hash set approach** with two sets, `set1` and
`set2`, and two result lists, `answer1` and `answer2`. First, we convert
both arrays into sets using `set()`. This automatically removes
duplicate elements and allows us to check whether a number exists in
another set efficiently. Next, we use a `for` loop to go through every
element in `set1`. If an element does not exist in `set2`, we add it to
`answer1`. After that, we use another `for` loop to go through every
element in `set2`. If an element does not exist in `set1`, we add it to
`answer2`. Finally, we return `[answer1, answer2]`, where the first list
contains numbers that appear only in `nums1`, and the second list
contains numbers that appear only in `nums2`.

## Complexity

The time complexity is **O(n + m)** on average because converting both
arrays into sets and checking their elements takes linear time overall.
The space complexity is **O(n + m)** because we create two sets and two
result lists that may store elements from both arrays.

## Edge Cases

The edge cases include both arrays containing exactly the same elements,
arrays having no common elements, arrays containing duplicate numbers,
one of the arrays being empty, and both arrays being empty.
