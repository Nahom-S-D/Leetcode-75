# 933. Number of Recent Calls

**Difficulty:** Easy\
**Topic:** Queue, Design, Data Stream

---

## Problem Description

You have a `RecentCounter` class which counts the number of recent requests within a certain time frame.

Implement the `RecentCounter` class:

* `RecentCounter()` Initializes the counter with zero recent requests.
* `int ping(int t)` Adds a new request at time `t`, where `t` represents some time in milliseconds, and returns the number of requests that have happened in the inclusive range `[t - 3000, t]`, that is, the new request plus every earlier request that is no more than `3000` milliseconds older.

It is **guaranteed** that every call to `ping` uses a strictly larger value of `t` than the previous call.

**Example 1:**

* Input: `["RecentCounter", "ping", "ping", "ping", "ping"]`\
  `[[], [1], [100], [3001], [3002]]`
* Output: `[null, 1, 2, 3, 3]`

---

## Python Solution

```python
class RecentCounter(object):
    def __init__(self):
        self.queue = []

    def ping(self, t):
        self.queue.append(t)
        while self.queue[0] < t - 3000:
            self.queue.pop(0)
        return len(self.queue)
```

---

## General Explanation

I used the **Queue** approach with a normal Python list instead of importing `deque`:

1. First, I created an empty list called `queue` inside the `__init__` method to store the timestamps of incoming ping requests.
2. Whenever the `ping()` method is called, I add the current timestamp `t` to the end of the list using `append()`.
3. Next, I use a `while` loop to check whether the first timestamp in the list (`self.queue[0]`) is smaller than `t - 3000`.
4. If it is, I remove that timestamp using `pop(0)` because it is outside the required `3000`-millisecond range. I repeat this process until the first timestamp is within the required range.
5. Finally, I return `len(self.queue)` to get the number of recent ping requests.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  In the worst case for a single `ping`, because `pop(0)` shifts the remaining list elements.
* **Space Complexity:** $O(1)$\
  Because the problem guarantees that ping timestamps are strictly increasing integers (at least 1 millisecond apart), so the list can contain at most 3001 timestamps.

---

## Edge Cases

* The first ping request.
* Multiple ping requests occurring within `3000` milliseconds.
* A ping request occurring **exactly** `3000` milliseconds after an earlier request (inclusive boundary).
* A new ping request that removes older timestamps outside the required time range.
