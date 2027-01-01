# 2390. Removing Stars From a String

**Difficulty:** Medium\
**Topic:** Stack, String

---

## Problem Description

You are given a string `s`, which contains stars `*`.

In one operation, you can:

* Choose a star in `s`.
* Remove the closest **non-star** character to its **left**, as well as remove the star itself.

Return *the string after **all** stars have been removed*.

**Notes:**

* The input will be generated such that the operation is always possible.
* It can be shown that the resulting string will always be unique.

---

## Python Solution

```python
class Solution(object):
    def removeStars(self, s):
        stack = []
        for char in s:
            if char == '*':
                stack.pop()
            else:
                stack.append(char)
        return ''.join(stack)
```

---

## General Explanation

We are given a string `s` containing lowercase letters and asterisks (`*`), and we are asked to remove all the asterisks along with the closest non-asterisk character to their left.

I used the **Stack** approach with a list called `stack` to keep track of the characters that remain in the string:

1. First, I created an empty list to store the characters.
2. Next, I used a `for` loop to iterate through every character in the string.
3. For each character, I checked whether it was an asterisk (`*`):
   * If it was an asterisk, I used `pop()` to remove the last character from the stack because that is the closest character to its left.
   * If the character was not an asterisk, I used `append()` to add it to the stack.
4. I repeated these steps until I went through the entire string.
5. Finally, I used `''.join(stack)` to combine the remaining characters into a string and returned the result.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  Because I iterate through the string once, and each character is added to or removed from the stack at most once.
* **Space Complexity:** $O(n)$\
  Because, in the worst case, the stack may store all the characters in the original string.

---

## Edge Cases

* A string containing no asterisks.
* A string where every character is removed by an asterisk.
* A string containing consecutive asterisks.
* A string containing only one character followed by an asterisk.
* A string where all the asterisks appear after the characters they remove.
