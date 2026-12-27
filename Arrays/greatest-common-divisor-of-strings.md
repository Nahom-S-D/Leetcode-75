# LeetCode 1071: Greatest Common Divisor of Strings

**Difficulty:** Easy\
**Topics:** String, Math, Number Theory\
**Language:** Python

## Problem

Given two strings, `str1` and `str2`, find the largest string that can
be concatenated multiple times to form both strings. If no such string
exists, return an empty string.

## Solution

``` python
class Solution(object):
    def gcdOfStrings(self, str1, str2):
        if str1 + str2 != str2 + str1:
            return ""

        a = len(str1)
        b = len(str2)

        while b:
            a, b = b, a % b

        gcd = a
        return str1[:gcd]
```

## 1. Problem in My Own Words

We are given two strings, `str1` and `str2`. We need to find the longest
possible string that can be repeated to form both original strings
exactly, without leaving any characters behind. If no such string
exists, we return an empty string.

## 2. Key Idea / Pattern

I used string concatenation and the Euclidean algorithm.

First, I checked whether `str1 + str2` is equal to `str2 + str1`. If the
two results are different, the strings cannot be formed by repeating the
same base string, so I return an empty string.

If they are equal, I use the Euclidean algorithm to find the greatest
common divisor (GCD) of the lengths of the two strings. That GCD tells
me how many characters the common base string contains.

## 3. Step-by-Step Approach

1.  Check whether `str1 + str2` is equal to `str2 + str1`.
2.  If they are not equal, return an empty string because there is no
    common repeating base string.
3.  Initialize `a` with the length of `str1` and `b` with the length of
    `str2`.
4.  Use a `while` loop that continues as long as `b` is not zero.
5.  Inside the loop, apply the Euclidean algorithm with
    `a, b = b, a % b`.
6.  When `b` becomes zero, `a` contains the GCD of the two string
    lengths.
7.  Return the first `a` characters of `str1` using `str1[:a]`.

## 4. Walkthrough

Suppose:

``` python
str1 = "ABCABC"
str2 = "ABC"
```

First, compare the two concatenations:

``` text
str1 + str2 = "ABCABCABC"
str2 + str1 = "ABCABCABC"
```

Since they are equal, we continue.

Next, initialize the lengths:

``` python
a = 6
b = 3
```

Apply the Euclidean algorithm:

  Iteration     `a`   `b` Update
  ----------- ----- ----- ------------------
  1               6     3 `a = 3`, `b = 0`

The loop stops because `b` is now zero. Therefore, the GCD is `a = 3`.

Finally, return the first three characters of `str1`:

``` python
str1[:3] = "ABC"
```

The function returns:

``` text
ABC
```

## 5. Complexity Analysis

Let `m` be the length of `str1` and `n` be the length of `str2`.

-   **Time Complexity: `O(m + n)`.** The concatenation comparison takes
    linear time in the total length of the strings. The Euclidean
    algorithm takes `O(log(min(m, n)))`, and slicing takes up to
    `O(min(m, n))`. The overall time complexity is therefore `O(m + n)`.
-   **Space Complexity: `O(m + n)`.** The concatenation comparison
    creates temporary strings whose total size is proportional to the
    combined input length. The returned substring can also require
    additional space.

## 6. Edge Cases

1.  Both strings are identical.
2.  One string is a repetition of the other.
3.  The strings have different character patterns and cannot be formed
    from the same repeating base string.
4.  Both strings are empty.
5.  One string is empty.

## 7. Attempts and Mistakes

A possible mistake is trying to calculate the GCD of the string lengths
without first checking whether the strings share a repeating pattern.
The length GCD alone does not guarantee that a common divisor string
exists. Comparing `str1 + str2` with `str2 + str1` checks whether the
strings are compatible before applying the Euclidean algorithm.
