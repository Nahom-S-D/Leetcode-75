# 649. Dota2 Senate

**Difficulty:** Medium\
**Topic:** String, Greedy, Queue

---

## Problem Description

In the world of Dota2, there are two parties: the **Radiant** (`R`) and the **Dire** (`D`).

The Dota2 senate consists of senators coming from two parties. Now the Senate wants to decide on a change in the Dota2 game. The voting for this change is a round-based procedure. In each round, each senator can exercise one of the two rights:

* **Ban one senator's right:** A senator can make another senator lose all his rights in this and all the following rounds.
* **Announce the victory:** If this senator found the senators who still have rights to vote are all from the same party, he can announce the victory and decide on the change in the game.

Given a string `senate` representing each senator's party belonging, return `"Radiant"` or `"Dire"` depending on which party will eventually announce the victory.

**Example:**

* Input: `senate = "RD"`
* Output: `"Radiant"`

---

## Python Solution

```python
class Solution(object):
    def predictPartyVictory(self, senate):
        radiant = []
        dire = []
        n = len(senate)
        for i in range(n):
            if senate[i] == 'R':
                radiant.append(i)
            else:
                dire.append(i)
        while radiant and dire:
            r = radiant.pop(0)
            d = dire.pop(0)
            if r < d:
                radiant.append(r + n)
            else:
                dire.append(d + n)
        if radiant:
            return "Radiant"
        else:
            return "Dire"
```

---

## General Explanation

We are given a string `senate` containing two types of senators: Radiant (`R`) and Dire (`D`). Each senator can ban an opponent from participating in future rounds, and we are asked to determine which party will eventually win.

I used the **Queue** approach with two lists, `radiant` and `dire`, to store the positions of senators from each party:

1. First, I created two empty lists (`radiant` and `dire`) and stored the length of the string in `n`.
2. Next, I used a `for` loop to iterate through the string and check each senator:
   * If the senator is `'R'`, I added its index `i` to the `radiant` list.
   * Otherwise, I added its index `i` to the `dire` list.
3. After storing all the positions, I used a `while` loop that continues as long as both lists are not empty:
   * I removed the first position from each list using `pop(0)` because these represent the next Radiant and Dire senators to take action.
   * I compared their positions:
     * If the Radiant senator's index is smaller (`r < d`), it acts first and bans the Dire senator. I add the Radiant senator back to the end of its list with `r + n` so it can participate in the next round.
     * Otherwise, the Dire senator acts first, bans the Radiant senator, and I add the Dire senator back using `d + n`.
4. I repeat this process until one of the lists becomes empty.
5. Finally, if the `radiant` list is not empty, I return `"Radiant"`; otherwise, I return `"Dire"`.

---

## Complexity Analysis

* **Time Complexity:** $O(n^2)$\
  In the worst case, because removing the first element from a Python list using `pop(0)` takes $O(n)$ time.
* **Space Complexity:** $O(n)$\
  Because the two lists together store at most $n$ active senator positions at a time.

---

## Edge Cases

* A string containing only Radiant senators (e.g., `"RRR"`).
* A string containing only Dire senators (e.g., `"DDD"`).
* A string where both parties have an equal number of senators.
* A string where one party's senators are positioned so that they can ban all the senators from the opposing party.