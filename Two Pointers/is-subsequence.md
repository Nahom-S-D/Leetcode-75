# LeetCode 392: Is Subsequence

**Difficulty:** Easy\
**Topics:** Two Pointers, String\
**Language:** Python

## Problem

Given two strings, `s` and `t`, determine whether `s` is a subsequence
of `t`.

A subsequence is formed by deleting some characters from a string
without changing the relative order of the remaining characters. The
characters do not have to be next to each other.

Return `True` if `s` is a subsequence of `t`; otherwise, return `False`.

## Solution

``` python
class Solution(object):
    def isSubsequence(self, s, t):
        i = 0
        j = 0

        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            j += 1

        return i == len(s)
```

## 1. Problem in My Own Words

We are given two strings, `s` and `t`. We need to check whether all the
characters in `s` appear in `t` in the same order. The characters do not
have to be next to each other, but their relative order must remain
unchanged.

## 2. Key Idea / Pattern

I used the **Two Pointers** approach. I initialized two variables, `i`
and `j`, to keep track of the positions in the two strings.

-   `i` tracks the current character in `s`.
-   `j` moves through the characters in `t`.

I compare the characters at both pointers. Whenever they match, I move
`i` forward because I have found the next required character from `s`. I
move `j` forward in every iteration to continue searching through `t`.

At the end, if `i` reaches the length of `s`, it means all characters in
`s` were found in the correct order.

## 3. Step-by-Step Approach

1.  Initialize `i = 0` and `j = 0`.
2.  Use a `while` loop that continues as long as `i` is less than the
    length of `s` and `j` is less than the length of `t`.
3.  Compare `s[i]` with `t[j]`.
4.  If the characters match, increment `i` to move to the next character
    in `s`.
5.  Increment `j` in every iteration to move to the next character in
    `t`.
6.  Continue until all characters in `s` have been matched or the end of
    `t` is reached.
7.  Return `i == len(s)`. This is `True` if every character in `s` was
    found in the correct order; otherwise, it is `False`.

## 4. Walkthrough

Suppose:

``` python
s = "abc"
t = "ahbgdc"
```

Initially, `i = 0` and `j = 0`.

  `t[j]`   `s[i]`   Match?     Updated `i`
  -------- -------- -------- -------------
  `a`      `a`      Yes                  1
  `h`      `b`      No                   1
  `b`      `b`      Yes                  2
  `g`      `c`      No                   2
  `d`      `c`      No                   2
  `c`      `c`      Yes                  3

The pointer `i` reaches the length of `s`, which is `3`. This means all
characters in `s` were found in `t` in the correct order.

The function returns:

``` python
True
```

## 5. Complexity Analysis

Let `m` be the length of `s` and `n` be the length of `t`.

-   **Time Complexity: `O(n)`.** The pointer `j` moves through `t` at
    most once. Each iteration performs a constant number of operations.
-   **Space Complexity: `O(1)`.** We only use two pointer variables, `i`
    and `j`, regardless of the input sizes.

## 6. Edge Cases

1.  `s` is an empty string. An empty string is a subsequence of any
    string.
2.  `t` is an empty string.
3.  Both strings are empty.
4.  `s` is longer than `t`.
5.  The characters in `s` appear in `t`, but not in the correct order.
6.  Both strings contain repeated characters.

## 7. Attempts and Mistakes

A possible mistake is moving the pointer `i` forward even when the
characters do not match. This would skip a character that still needs to
be found. The pointer `i` should move only when a match is found, while
`j` should move forward during every iteration.
