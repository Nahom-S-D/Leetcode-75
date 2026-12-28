# 443. String Compression

**Difficulty:** Medium\
**Topics:** Two Pointers, String, Arrays\
**LeetCode Study Plan:** LeetCode 75

---

## Problem Description

Given an array of characters `chars`, compress it using the following algorithm:

Begin with an empty string `s`. For each group of **consecutive repeating characters** in `chars`:

* If the group's length is `1`, append the character to `s`.
* Otherwise, append the character followed by the group's length.

The compressed string `s` **should not be returned separately**, but instead be stored **in the input character array `chars`**. Group lengths that are `10` or longer must be split into multiple characters in `chars`.

After modifying the input array in-place, return *the new length of the array*. You must write an algorithm that uses only constant extra space.

---

## Approach & Explanation (Two Pointers)

I used a two-pointer approach with variables `x` (read pointer) and `y` (write pointer):

1. **Read & Count:** The pointer `x` scans through the array. For each new group, we store the current character `char = chars[x]` and use an inner `while` loop to count its consecutive occurrences while incrementing `x` and `count`.
2. **Write Character:** We write `char` to the array at index `y` and increment `y`.
3. **Write Count:** If `count > 1`, we convert `count` into a string and iterate through each digit, writing it into `chars[y]` and incrementing `y`. This naturally handles multi-digit counts (e.g., `12` becomes `'1'`, `'2'`).
4. **Return New Length:** Once `x` reaches the end of the array, we return `y`, which represents the new length of the compressed array.

---

## Solution Code (Python)

```python
class Solution(object):
    def compress(self, chars):
        x = 0
        y = 0
        while x < len(chars):
            char = chars[x]
            count = 0
            while x < len(chars) and chars[x] == char:
                x += 1
                count += 1
            chars[y] = char
            y += 1
            if count > 1:
                for digit in str(count):
                    chars[y] = digit
                    y += 1
        return y
```

---

## Performance

* **Status:** Solved / Accepted
* **Sample Test Cases:** Accepted (`0 ms` runtime on sample cases)

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  We iterate through the array only once with the read pointer `x`, and each character is visited a constant number of times.
* **Space Complexity:** $O(1)$\
  We modify the original `chars` array in-place without allocating a separate array.

---

## Edge Cases Considered

* Array contains only **one character**.
* Characters that **do not repeat** (no count should be appended).
* **All characters** in the array are the same.
* Groups with **multi-digit counts** (length $\ge 10$, split into individual digit characters).
* Consecutive groups with **different characters**.
