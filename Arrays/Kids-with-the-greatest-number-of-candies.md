# LeetCode 1431: Kids With the Greatest Number of Candies

**Difficulty:** Easy\
**Topics:** Array\
**Language:** Python

## Problem

Given an integer list `candies`, where each element represents the
number of candies a child has, and an integer `extraCandies`, determine
whether each child would have the greatest number of candies if they
received all the extra candies.

Return a Boolean list. Each position should contain `True` if that child
would have at least as many candies as the current maximum, and `False`
otherwise.

## Solution

``` python
class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        result = []

        for i in candies:
            if i + extraCandies >= max(candies):
                result.append(True)
            else:
                result.append(False)

        return result
```

## 1. Problem in My Own Words

We are given a list of integers representing how many candies each child
has and another integer representing the extra candies. We need to check
each child individually to see whether giving them all the extra candies
would make their total equal to or greater than the current highest
number of candies. We return the answers in a list of Boolean values.

## 2. Key Idea / Pattern

I used a `for` loop and a conditional statement to check each child's
possible total. For every value in the `candies` list, I add
`extraCandies` and compare the result with the maximum number of candies
currently held by any child. If the new total is greater than or equal
to the current maximum, I append `True`; otherwise, I append `False`.

## 3. Step-by-Step Approach

1.  Initialize an empty list called `result`.
2.  Use a `for` loop to iterate through each child's candy count in
    `candies`.
3.  Add `extraCandies` to the current child's candy count.
4.  Compare the new total with `max(candies)`.
5.  If the new total is greater than or equal to the current maximum,
    append `True` to `result`.
6.  Otherwise, append `False`.
7.  After checking every child, return `result`.

## 4. Walkthrough

Suppose:

``` python
candies = [2, 3, 5, 1, 3]
extraCandies = 3
```

The current maximum number of candies is `5`.

We check each child:

    Child's candies   After receiving 3 extra At least 5?   Result
  ----------------- ------------------------- ------------- ---------
                  2                         5 Yes           `True`
                  3                         6 Yes           `True`
                  5                         8 Yes           `True`
                  1                         4 No            `False`
                  3                         6 Yes           `True`

The function returns:

``` python
[True, True, True, False, True]
```

## 5. Complexity Analysis

Let `n` be the number of children (the length of `candies`).

-   **Time Complexity: `O(n^2)`.** The `for` loop runs `n` times. During
    each iteration, `max(candies)` scans the list and takes `O(n)` time.
    Therefore, the total time complexity is `O(n × n)`, or `O(n^2)`.
-   **Space Complexity: `O(n)`.** The `result` list stores one Boolean
    value for each child.

## 6. Edge Cases

1.  The list contains only one child.
2.  All children have the same number of candies.
3.  `extraCandies` is zero.
4.  Every child can reach or exceed the current maximum after receiving
    the extra candies.
5.  No child other than the current maximum-candy child can reach the
    current maximum.

## 7. Attempts and Mistakes

A possible mistake is comparing each child's new total with the wrong
value, such as the previous child's total, instead of the maximum number
of candies in the entire list. Using `max(candies)` ensures that every
child is compared against the same current maximum.
