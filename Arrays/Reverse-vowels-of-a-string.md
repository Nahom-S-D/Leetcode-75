# LeetCode 345: Reverse Vowels of a String

**Difficulty:** Easy\
**Topics:** Two Pointers, String\
**Language:** Python

## Problem

Given a string `s`, reverse only the vowels in the string and return the
resulting string. All other characters must remain in their original
positions. Both uppercase and lowercase vowels should be considered.

## Solution

``` python
class Solution(object):
    def reverseVowels(self, s):
        vowels = "aeiouAEIOU"
        vowel_list = []
        arr = list(s)

        for char in arr:
            if char in vowels:
                vowel_list.append(char)

        vowel_list.reverse()
        j = 0

        for i in range(len(arr)):
            if arr[i] in vowels:
                arr[i] = vowel_list[j]
                j += 1

        return "".join(arr)
```

## 1. Problem in My Own Words

We are given a string and need to reverse the order of only its vowels
while keeping all consonants and other characters in their original
positions. We must consider both uppercase and lowercase vowels.

## 2. Key Idea / Pattern

I used a list to collect all the vowels from the original string. Then,
I reversed that list using Python's built-in `reverse()` method. After
that, I iterated through the original string (converted into a list) and
replaced each vowel with the next vowel from the reversed list.

Finally, I used `"".join(arr)` to convert the modified list of
characters back into a string.

## 3. Step-by-Step Approach

1.  Define a string called `vowels` containing all lowercase and
    uppercase vowels.
2.  Initialize an empty list called `vowel_list` to store the vowels
    found in the input.
3.  Convert the input string into a list called `arr` so that its
    characters can be modified.
4.  Iterate through `arr` and append every vowel to `vowel_list`.
5.  Reverse `vowel_list` using the built-in `reverse()` method.
6.  Initialize `j = 0` to track the current position in the reversed
    vowel list.
7.  Iterate through every index of `arr`.
8.  Whenever the character at the current index is a vowel, replace it
    with `vowel_list[j]` and increment `j`.
9.  Join the modified character list into a string and return it.

## 4. Walkthrough

Suppose:

``` python
s = "hello"
```

First, convert the string into a list:

``` python
arr = ["h", "e", "l", "l", "o"]
```

Collect the vowels:

``` python
vowel_list = ["e", "o"]
```

Reverse the vowel list:

``` python
vowel_list = ["o", "e"]
```

Now iterate through `arr` and replace only the vowels:

    Index Original character   Action             Updated list
  ------- -------------------- ------------------ -----------------------------
        0 `h`                  Keep unchanged     `["h", "e", "l", "l", "o"]`
        1 `e`                  Replace with `o`   `["h", "o", "l", "l", "o"]`
        2 `l`                  Keep unchanged     `["h", "o", "l", "l", "o"]`
        3 `l`                  Keep unchanged     `["h", "o", "l", "l", "o"]`
        4 `o`                  Replace with `e`   `["h", "o", "l", "l", "e"]`

Finally, join the list back into a string:

``` python
"holle"
```

The function returns `"holle"`.

## 5. Complexity Analysis

Let `n` be the length of the input string.

-   **Time Complexity: `O(n)`.** We iterate through the string once to
    collect the vowels and once more to replace them. Reversing the
    vowel list also takes linear time in the number of vowels. These
    operations result in an overall time complexity of `O(n)`.
-   **Space Complexity: `O(n)`.** We convert the input string into a
    list and create another list to store the vowels. In the worst case,
    both lists can contain up to `n` characters.

## 6. Edge Cases

1.  The string does not contain any vowels.
2.  The string consists entirely of vowels.
3.  The string contains only one vowel.
4.  The string contains only one character.
5.  The string contains a mixture of uppercase and lowercase vowels.
6.  The string is empty.

## 7. Attempts and Mistakes

A possible mistake is reversing the entire string instead of reversing
only the vowels. Another possible difficulty is replacing vowels in the
wrong order or changing consonants accidentally. Keeping the vowels in a
separate list and replacing only positions that contain vowels helps
avoid these problems.
