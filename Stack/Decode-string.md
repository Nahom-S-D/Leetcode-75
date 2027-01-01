# 394. Decode String

**Difficulty:** Medium\
**Topic:** String, Stack, Recursion

---

## Problem Description

Given an encoded string, return its decoded string.

The encoding rule is: `k[encoded_string]`, where the `encoded_string` inside the square brackets is being repeated exactly `k` times. Note that `k` is guaranteed to be a positive integer.

You may assume that the input string is always valid; there are no extra white spaces, square brackets are well-formed, etc. Furthermore, you may assume that the original data does not contain any digits and that digits are only for those repeat numbers, `k`. For example, there will not be input like `3a` or `2[4]`.

The test cases are generated so that the length of the output will never exceed $10^5$.

**Example 1:**

* Input: `s = "3[a]2[bc]"`
* Output: `"aaabcbc"`

---

## Python Solution

```python
class Solution(object):
    def decodeString(self, s):
        stack = []
        current = ""
        number = 0
        for char in s:
            if char.isdigit():
                number = number * 10 + int(char)
            elif char == '[':
                stack.append((current, number))
                current = ""
                number = 0
            elif char == ']':
                previous, repeat = stack.pop()
                current = previous + current * repeat
            else:
                current += char
        return current
```

---

## General Explanation

We are given an encoded string `s`, and we are asked to decode it by repeating the characters inside square brackets according to the number before each opening bracket.

I used the **Stack** approach with three variables: `stack`, `current`, and `number`:

1. First, I created an empty `stack` to store the previous strings and their repetition numbers.
2. I initialized `current` as an empty string to keep track of the characters I am currently decoding, and `number` as `0` to store the repetition count.
3. Next, I used a `for` loop to iterate through every character in the string:
   * If the character is a **digit**, I update `number` by multiplying its current value by `10` and adding the new digit (`number = number * 10 + int(char)`). This handles multi-digit repetition counts.
   * If the character is an **opening bracket `[`**, I push the `current` string and `number` onto the stack as a tuple. Then, I reset `current` and `number` to start decoding the new section inside the brackets.
   * If the character is a **closing bracket `]`**, I use `pop()` to retrieve the `previous` string and `repeat` count from the stack. I then repeat the current string using `current * repeat` and concatenate it to `previous`.
   * Otherwise (if the character is a **letter**), I append it to `current`.
4. After processing the entire string, I return `current`, which contains the fully decoded string.

---

## Complexity Analysis

* **Time Complexity:** $O(n + L)$\
  Where $n$ is the length of the encoded string and $L$ is the length of the decoded string, because I process each input character and construct the final output.
* **Space Complexity:** $O(n + L)$\
  Because the stack stores intermediate strings and the decoded result requires additional space proportional to its length.

---

## Edge Cases

* A string without any brackets.
* A string containing multiple-digit repetition numbers.
* Nested brackets (e.g., `3[a2[c]]`).
* A string with multiple separate encoded sections.
* A string where a section is repeated only once (`1[...]`).
