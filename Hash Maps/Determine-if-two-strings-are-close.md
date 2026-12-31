# 1657. Determine if Two Strings Are Close

**Difficulty:** Medium\
**Topic:** Hash Maps / Sorting

## Problem Overview

Two strings `word1` and `word2` are considered **close** if one can be transformed into the other using any number of the following two operations:

1. **Swap positions:** Swap any two existing characters in the string.
2. **Swap frequencies (relabel):** Transform every occurrence of one existing character into another existing character, and simultaneously transform every occurrence of the second character into the first.

Return `True` if `word1` and `word2` are close, and `False` otherwise.

---

## Solution (Python)

```python
class Solution(object):
    def closeStrings(self, word1, word2):
        if len(word1) != len(word2):
            return False
        count1 = {}
        count2 = {}
        for char in word1:
            count1[char] = count1.get(char, 0) + 1
        for char in word2:
            count2[char] = count2.get(char, 0) + 1
        if set(count1.keys()) != set(count2.keys()):
            return False
        if sorted(count1.values()) != sorted(count2.values()):
            return False
        return True
```

---

## General Explanation

This solution uses a **hash map and sorting** approach with two dictionaries, `count1` and `count2`, to track character frequencies:

1. **Length Check:** First, verify that `word1` and `word2` have the same length. If they differ, return `False` immediately since neither operation changes string length.
2. **Count Frequencies:** Use two `for` loops and the dictionary `.get()` method to populate `count1` and `count2` with how often each character appears in each string.
3. **Compare Unique Characters:** Convert the keys of both dictionaries to sets (`set(count1.keys())` and `set(count2.keys())`). Because operations can only relabel or swap *existing* characters, both strings must contain the exact same set of distinct characters.
4. **Compare Frequency Distributions:** Extract the frequency counts using `.values()`, sort both lists, and compare them. Since Operation 2 lets us swap the counts between any two characters, the sorted frequency distributions must match identically.
5. If all checks pass, return `True`.

---

## Complexity Analysis

* **Time Complexity:** $O(n \log n)$ (or $O(n)$ assuming a fixed alphabet size of $k = 26$ lowercase English letters, where sorting the frequencies takes $O(k \log k) = O(1)$).
* **Space Complexity:** $O(n)$ in general (or $O(1)$ for a fixed 26-letter alphabet), for storing the character frequency dictionaries.

---

## Edge Cases

* Two identical strings.
* Two strings with the same characters arranged in different orders (anagrams).
* Two strings containing different distinct characters.
* Two strings with the same length and same character set, but different frequency distributions.
* Two strings with different lengths.
