# 735. Asteroid Collision

**Difficulty:** Medium (noted as Easy in your doc)\
**Topic:** Array, Stack, Simulation

---

## Problem Description

We are given an array `asteroids` of integers representing asteroids in a row. For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning left). Each asteroid moves at the same speed.

Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size, both will explode. Two asteroids moving in the same direction will never meet.

**Example:**

* Input: `asteroids = [5, 10, -5]`
* Output: `[5, 10]`

---

## Python Solution

```python
class Solution(object):
    def asteroidCollision(self, asteroids):
        stack = []
        for asteroid in asteroids:
            while stack and asteroid < 0 and stack[-1] > 0:
                if stack[-1] < abs(asteroid):
                    stack.pop()
                    continue
                elif stack[-1] == abs(asteroid):
                    stack.pop()
                break
            else:
                stack.append(asteroid)
        return stack
```

---

## General Explanation

We are given an array called `asteroids`, where each number represents an asteroid's size and direction. Positive numbers move to the right, while negative numbers move to the left. We are asked to determine which asteroids remain after all collisions.

I used the **Stack** approach with a list called `stack` to keep track of the asteroids that survive:

1. First, I created an empty stack.
2. Next, I used a `for` loop to iterate through every asteroid in the array.
3. I used a `while` loop to check whether a collision could happen. A collision is only possible when:
   * The `stack` is not empty.
   * The current asteroid is moving left (negative).
   * The last asteroid in the stack is moving right (positive).
4. If these conditions are true, I compare their sizes:
   * If the asteroid on the stack is smaller (`stack[-1] < abs(asteroid)`), I remove it using `pop()` and `continue` checking because the current asteroid might collide with another asteroid.
   * If both asteroids have the same size (`stack[-1] == abs(asteroid)`), I remove the last asteroid from the stack because both asteroids are destroyed, and `break`.
   * If the asteroid on the stack is larger, I leave it in the stack and `break` because the current asteroid is destroyed.
5. If no collision destroys the current asteroid (using Python's `while-else`), I add it to the stack using `append()`.
6. Finally, I return the `stack` because it contains all the asteroids that survived.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$\
  Because I go through the array once, and each asteroid is added to and removed from the stack at most once.
* **Space Complexity:** $O(n)$\
  Because, in the worst case, all asteroids can be stored in the stack without any collisions.

---

## Edge Cases

* An array containing only positive asteroids.
* An array containing only negative asteroids.
* Two asteroids moving in opposite directions with equal sizes.
* A smaller asteroid colliding with a larger asteroid.
* A larger asteroid destroying multiple smaller asteroids.
* An array where no collisions occur.
