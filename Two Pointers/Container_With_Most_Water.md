# LeetCode 11 -- Container With Most Water

## Python Solution

``` python
class Solution(object):
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        maximum = 0

        while left < right:
            area = (right - left) * min(height[left], height[right])
            maximum = max(maximum, area)

            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1

        return maximum
```

## General Explanation

We are given an integer array `height` where each element represents the
height of a vertical line, and we are asked to find two lines that can
form a container holding the maximum amount of water. I used the
two-pointer approach by initializing two variables, `left` and `right`,
at the beginning and end of the array respectively. I also initialized
`maximum` to 0 to keep track of the largest area found. While `left` is
smaller than `right`, I calculate the area by multiplying the distance
between the two pointers by the smaller of their heights. I update
`maximum` whenever I find a larger area. Then, I move the pointer
pointing to the shorter line inward because moving the taller line
cannot increase the height of the container. I repeat this process until
the two pointers meet and return `maximum`.

## Complexity

The time complexity is O(n) because the two pointers move toward each
other, and each position is checked once. The space complexity is O(1)
because we only use a few variables regardless of the input size.

## Edge Cases

The edge cases include an array containing only two elements, an array
where all heights are equal, an array with increasing or decreasing
heights, an array containing zeros, and an array where the maximum area
is formed by lines that are not at the beginning or end.
