# 2352. Equal Row and Column Pairs

**Difficulty:** Medium\
**Topic:** Hash Map

## Problem Statement

Given a **0-indexed** $n \times n$ integer matrix `grid`, return the number of pairs $(r_i, c_j)$ such that row $r_i$ and column $c_j$ are equal.

A row and column pair is considered equal if they contain the same elements in the same order (i.e., an equal array).

### Example

**Example 1:**

```text
Input: grid = [[3,2,1],[1,7,6],[2,7,7]]
Output: 1
Explanation: There is 1 equal row and column pair:
- (Row 2, Column 1): [2,7,7]
```

---

## Solution (Python)

```python
class Solution(object):
    def equalPairs(self, grid):
        count = {}
        for row in grid:
            row = tuple(row)
            count[row] = count.get(row, 0) + 1
        answer = 0
        for col in zip(*grid):
            col = tuple(col)
            if col in count:
                answer += count[col]
        return answer
```

---

## General Explanation

We are given an $n \times n$ matrix called `grid`, and we are asked to count how many pairs of rows and columns are equal.

This solution uses a **hash map** approach with a dictionary called `count` to store each row and how many times it appears:

1. Create an empty dictionary `count`.
2. Use a `for` loop to iterate through every `row` in `grid`. Since lists cannot be used as dictionary keys, convert each row into a tuple using `tuple(row)`.
3. Use `.get()` to record how many times each row tuple appears in `count`.
4. Initialize a variable `answer` to `0`.
5. Use `zip(*grid)` to iterate through the columns of the matrix as separate sequences. Convert each column into a tuple so it can be compared with the row tuples in `count`.
6. Check if the column tuple exists as a key in `count`. If it does, add its frequency (`count[col]`) to `answer`. We add the frequency instead of just `1` because the same row might appear more than once, and each matching row creates a separate equal row-column pair.
7. Finally, return `answer`.

---

## Complexity Analysis

* **Time Complexity:** $O(n^2)$, because we go through all elements in the matrix to store the rows and then go through all columns to compare them with the stored rows.
* **Space Complexity:** $O(n^2)$, because the dictionary may store up to $n$ rows, with each row containing $n$ elements.

---

## Edge Cases

* A matrix where all rows and columns are equal.
* A matrix where no row matches any column.
* A matrix containing duplicate rows.
* A matrix containing duplicate columns.
* A matrix where only one row-column pair is equal.
