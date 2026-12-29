# LeetCode 1679 -- Max Number of K-Sum Pairs

## Python Solution

``` python
class Solution(object):
    def maxOperations(self, nums, k):
        nums.sort()
        left = 0
        right = len(nums) - 1
        count = 0

        while left < right:
            total = nums[left] + nums[right]

            if total == k:
                count += 1
                left += 1
                right -= 1
            elif total < k:
                left += 1
            else:
                right -= 1

        return count
```

## General Explanation

We are given an integer array `nums` and an integer `k`, and we are
asked to find the maximum number of operations where each operation
removes two numbers whose sum is equal to `k`. I used the two-pointer
approach after sorting the array using `nums.sort()`. I initialized two
variables, `left` and `right`, at the beginning and end of the array
respectively, and initialized `count` to 0 to keep track of the number
of valid pairs. While `left` is smaller than `right`, I calculate the
sum of the two elements. If their sum is equal to `k`, I increase
`count` by 1 and move both pointers inward because those two elements
have been used. If the sum is smaller than `k`, I move `left` forward to
get a larger value. If the sum is greater than `k`, I move `right`
backward to get a smaller value. I repeat this process until the two
pointers meet and return `count`.

## Complexity

The time complexity is O(n log n) because sorting the array takes O(n
log n), and the two-pointer traversal takes O(n). The space complexity
is O(1) auxiliary space because we only use a few extra variables for
the pointers and counter, excluding any internal space used by the
sorting algorithm.

## Edge Cases

The edge cases include an array containing fewer than two elements, an
array where no two numbers add up to `k`, an array containing duplicate
numbers that can form multiple valid pairs, an array where all elements
are equal, and an array where only one valid pair can be formed.
