# 151. Reverse Words in a String

**Difficulty:** Medium\
**Topics:** Arrays, Strings, Two Pointers\
**LeetCode Study Plan:** LeetCode 75

---

## Problem Description

Given a string `s` containing words separated by spaces, reverse the order of the words in the string and return the resulting string. The returned string should have a single space separating the words, with no leading or trailing spaces.

---

## Approach & Explanation

I used Python's built-in string and list methods for a clean and efficient solution:

1. **Split:** `s.split()` splits the string into a list of words while automatically handling and removing any leading, trailing, or multiple consecutive spaces.
2. **Reverse:** `words.reverse()` reverses the list of words in place.
3. **Join:** `" ".join(words)` concatenates the reversed words back into a single string separated by a single space.

---

## Solution Code (Python)

```python
class Solution(object):
    def reverseWords(self, s):
        words = s.split()
        words.reverse()
        return " ".join(words)
```

---

## Performance

* **Status:** Accepted (62 / 62 testcases passed)
* **Runtime:** `0 ms` (Beats **100.00%**)
* **Memory:** `12.24 MB` (Beats **67.62%**)

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  Splitting the string into words, reversing the list, and joining the words back into a string all take linear time relative to the length of the input string $n$.
* **Space Complexity:** $O(n)$\
  The `split()` method creates a separate list to store the words extracted from the original string.

---

## Edge Cases Considered

* String contains only **one word**.
* String contains **multiple spaces** between words.
* String has **leading or trailing spaces**.
* String is **empty**.
* String contains **only spaces**.
