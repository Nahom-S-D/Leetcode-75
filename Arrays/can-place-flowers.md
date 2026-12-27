# LeetCode 605: Can Place Flowers

**Difficulty:** Easy\
**Topics:** Array, Greedy\
**Language:** Python

## Problem

You are given an integer array `flowerbed`, where `0` represents an
empty plot and `1` represents a plot that already contains a flower.
Flowers cannot be planted in adjacent plots.

You are also given an integer `n`, representing the number of additional
flowers you want to plant. Return `True` if all `n` flowers can be
planted without violating the rule, and `False` otherwise.

## Solution

``` python
class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        for i in range(0, len(flowerbed)):
            if flowerbed[i] == 0:
                if ((i == 0 or flowerbed[i - 1] == 0) and
                    (i == len(flowerbed) - 1 or flowerbed[i + 1] == 0)):
                    flowerbed[i] = 1
                    n -= 1

        return n <= 0
```

## 1. Problem in My Own Words

We are given an array representing a flowerbed. A value of `0` means
that a plot is empty, while `1` means that a flower is already planted
there. We need to determine whether we can plant `n` additional flowers
without placing flowers in adjacent plots. We return `True` if we can
plant all the required flowers and `False` if we cannot.

## 2. Key Idea / Pattern

I used the Greedy Algorithm approach. I iterate through the flowerbed
and plant a flower whenever I find an empty plot with no flower in the
previous or next plot. Whenever I successfully plant a flower, I change
that position from `0` to `1` and decrease `n` by one.

By updating the flowerbed immediately, the next iteration can account
for the newly planted flower and avoid planting in an adjacent plot.

## 3. Step-by-Step Approach

1.  Use a `for` loop to iterate through every position in the
    `flowerbed` array.
2.  Check whether the current position contains `0`, meaning it is
    empty.
3.  Check whether the current position is the first plot or the previous
    plot is empty.
4.  Also check whether the current position is the last plot or the next
    plot is empty.
5.  If both conditions are satisfied, plant a flower by changing the
    current position to `1`.
6.  Decrease `n` by one because one additional flower has been planted.
7.  Continue checking the remaining positions.
8.  Return `n <= 0`. This returns `True` if all the required flowers
    have been planted; otherwise, it returns `False`.

## 4. Walkthrough

Suppose:

``` python
flowerbed = [1, 0, 0, 0, 1]
n = 1
```

We iterate through the flowerbed:

    Index   Current value Can plant?                              Flowerbed after checking
  ------- --------------- --------------------------------------- --------------------------
        0               1 No, already occupied                    `[1, 0, 0, 0, 1]`
        1               0 No, previous plot has a flower          `[1, 0, 0, 0, 1]`
        2               0 Yes, both neighboring plots are empty   `[1, 0, 1, 0, 1]`
        3               0 No, previous plot now has a flower      `[1, 0, 1, 0, 1]`
        4               1 No, already occupied                    `[1, 0, 1, 0, 1]`

At index `2`, we successfully plant one flower and decrease `n` from `1`
to `0`.

After the loop finishes, the function checks:

``` python
n <= 0
```

Since `n` is `0`, the function returns:

``` python
True
```

## 5. Complexity Analysis

Let `m` be the length of the `flowerbed` array.

-   **Time Complexity: `O(m)`.** The loop visits each position in the
    flowerbed once. Each position requires only a constant number of
    checks and updates.
-   **Space Complexity: `O(1)`.** The algorithm uses a constant amount
    of additional memory. It modifies the existing `flowerbed` array
    directly rather than creating another array.

## 6. Edge Cases

1.  The flowerbed contains only one position.
2.  The flowerbed is completely empty.
3.  The flowerbed is already full.
4.  The number of flowers to be planted, `n`, is zero.
5.  There are not enough empty positions to plant all the required
    flowers.
6.  An empty plot is at the beginning or end of the flowerbed.

## 7. Attempts and Mistakes

A possible mistake is checking only whether the current plot is empty
without checking both neighboring plots. This could result in planting
flowers next to each other. The boundary conditions are also important:
the first plot has no previous neighbor, and the last plot has no next
neighbor. Checking these cases separately prevents invalid index access.
