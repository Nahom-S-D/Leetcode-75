# LeetCode 1768: Merge Strings Alternately

**Difficulty:** Easy\
**Topics:** Array, String\
**Language:** Python

## Problem

Given two strings, `word1` and `word2`, merge them by adding their
characters one at a time, alternating between the two strings. Start
with `word1`. If one string is longer than the other, append the
remaining characters to the end of the merged string.

Return the merged string.

## Solution

``` python
class Solution(object):
    def mergeAlternately(self, word1, word2):
        result = ""

        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                result += word1[i]
            if i < len(word2):
                result += word2[i]

        return result
```

## 1. Problem in My Own Words

We are given two strings. We need to create a new string by taking one
character from the first string, then one character from the second
string, and continuing this alternating pattern. If one string has extra
characters after the other string ends, we append those characters to
the result.

## 2. Key Idea / Pattern

I used a `for` loop and conditional statements to iterate through the
strings by index. The loop runs for as many positions as the longer
string contains. At each position, the code checks whether each string
still has a character at that index before adding it to the result.

## 3. Step-by-Step Approach

1.  Initialize an empty string called `result`.
2.  Use `max(len(word1), len(word2))` to determine the number of loop
    iterations.
3.  For each index `i`, check whether `i` is less than the length of
    `word1`.
4.  If the condition is true, append `word1[i]` to `result`.
5.  Check whether `i` is less than the length of `word2`.
6.  If the condition is true, append `word2[i]` to `result`.
7.  After the loop finishes, return `result`.

## 4. Walkthrough

Suppose:

``` python
word1 = "abc"
word2 = "pq"
result = ""
```

The loop runs three times because the longer string, `word1`, has three
characters.

  Index   Character from `word1`   Character from `word2`   Result
  ------- ------------------------ ------------------------ ---------
  0       `a`                      `p`                      `ap`
  1       `b`                      `q`                      `apbq`
  2       `c`                      No character             `apbqc`

At index `2`, `word2` has no character, so only `c` is added. The
function returns:

``` text
apbqc
```

## 5. Complexity Analysis

Let `m` be the length of `word1` and `n` be the length of `word2`.

-   **Time Complexity: `O((m + n)^2)` in the worst case.** The loop runs
    `max(m, n)` times, but repeatedly using `+=` to build a Python
    string can require copying the existing string because strings are
    immutable. Across all additions, this can result in quadratic time.
-   **Space Complexity: `O(m + n)`.** The resulting string contains
    every character from both input strings.

## 6. Edge Cases

1.  Both strings have the same length.
2.  The first string is longer than the second string.
3.  The second string is longer than the first string.
4.  Both strings are empty.
5.  One of the strings is empty.

## 7. Attempts and Mistakes

A possible difficulty is assuming that both strings always have the same
length. If the code tries to access a character at an index that does
not exist, it can cause an index-out-of-range error. Checking each
string's length before accessing its character prevents this. Using the
length of the longer string for the loop also ensures that no remaining
characters are skipped.
