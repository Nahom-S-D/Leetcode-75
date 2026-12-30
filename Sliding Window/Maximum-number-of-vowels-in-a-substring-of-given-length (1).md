# 1456. Maximum Number of Vowels in a Substring of Given Length

**Difficulty:** Medium\
**Topic:** Sliding Window

## Submission Result

* **Status:** Accepted (107 / 107 testcases passed)
* **Runtime:** 98 ms (Beats 72.07%)
* **Memory:** 15.75 MB (Beats 56.36%)

---

## Solution (Python)

```python
class Solution(object):
    def maxVowels(self, s, k):
        vowels = "aeiou"
        count = 0
        for i in range(k):
            if s[i] in vowels:
                count += 1
        maximum = count
        for i in range(k, len(s)):
            if s[i] in vowels:
                count += 1
            if s[i-k] in vowels:
                count -= 1
            maximum = max(maximum, count)
        return maximum
```

---

## General Explanation

We are given a string `s` and an integer `k`, and we are asked to find the maximum number of vowels in any substring of length `k`.

This solution uses the **sliding window** approach with two variables, `count` and `maximum`:

1. First, check the first `k` characters using a `for` loop and count how many vowels they contain.
2. Store this initial count in `maximum` to keep track of the highest number of vowels found.
3. Then, iterate through the remaining characters of the string:
   * Add `1` to `count` if the new character entering the window (`s[i]`) is a vowel.
   * Subtract `1` from `count` if the character leaving the window (`s[i-k]`) is a vowel.
4. After each movement, update `maximum` if the current window contains more vowels.
5. Finally, return `maximum`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, because we check every character only once as the window moves through the string.
* **Space Complexity:** $O(1)$, because we only use a few variables and a fixed string containing the vowels.

---

## Edge Cases

* A string containing no vowels.
* A string where all characters are vowels.
* When $k$ is equal to the length of the string.
* When $k = 1$.
* When the maximum number of vowels appears in the first or last possible window.
