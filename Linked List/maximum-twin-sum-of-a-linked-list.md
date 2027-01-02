# 2130. Maximum Twin Sum of a Linked List

**Topic:** Linked List\
**Difficulty:** Medium

## Problem Statement

In a linked list of size $n$, where $n$ is **even**, the $i^{\text{th}}$ node (**0-indexed**) of the linked list is known as the **twin** of the $(n - 1 - i)^{\text{th}}$ node, if $0 \le i \le (n / 2) - 1$.

* For example, if $n = 4$, then node $0$ is the twin of node $3$, and node $1$ is the twin of node $2$. These are the only nodes with twins for $n = 4$.

The **twin sum** is defined as the sum of a node and its twin.

Given the `head` of a linked list with even length, return *the **maximum twin sum** of the linked list*.

---

## Solution (Python)

```python
class Solution(object):
    def pairSum(self, head):
        slow = head
        fast = head
        previous = None
        
        while fast and fast.next:
            fast = fast.next.next
            nextNode = slow.next
            slow.next = previous
            previous = slow
            slow = nextNode
            
        maximum = 0
        while slow:
            total = previous.val + slow.val
            maximum = max(maximum, total)
            previous = previous.next
            slow = slow.next
            
        return maximum
```

---

## General Explanation

We are given a linked list with an even number of nodes and asked to find the maximum twin sum. Twin nodes are pairs of nodes whose positions add up to $n - 1$ (using 0-based indexing). To solve this in place, I used the **slow and fast pointer** approach combined with **reversing the first half** of the linked list.

1. **Initialization:** Initialize `slow` and `fast` at `head`, and `previous` as `None`.
2. **Find Middle & Reverse First Half:** Use a `while` loop (`while fast and fast.next`) to find the middle of the linked list while reversing the first half at the same time:
   * Move `fast` two steps forward (`fast.next.next`).
   * Store `slow.next` in `nextNode` so we do not lose access to the remaining nodes.
   * Reverse the link of the current `slow` node by setting `slow.next = previous`.
   * Move `previous` forward to `slow` and `slow` forward to `nextNode`.
3. **Calculate Twin Sums:** When the first loop finishes, `previous` points to the head of the reversed first half, while `slow` points to the beginning of the second half.
   * Initialize `maximum` to `0`.
   * Use another `while` loop (`while slow`) to compare corresponding nodes from both halves.
   * For each pair, add their values (`previous.val + slow.val`) and update `maximum` if the current twin sum is greater.
   * Move both `previous` and `slow` one step forward after each comparison.
4. **Return:** Return `maximum`, which represents the largest twin sum.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, where $n$ is the number of nodes in the linked list. We traverse the linked list to find the middle and reverse the first half, then traverse both halves together to calculate the twin sums.
* **Space Complexity:** $O(1)$, as we only use a few pointer variables (`slow`, `fast`, `previous`, `nextNode`, `maximum`, `total`) and modify the existing links without creating another linked list.

---

## Edge Cases

* Linked list containing only two nodes.
* Linked list where all node values are equal.
* Linked list containing negative values (if permitted; `maximum` would need to be initialized to $-\infty$).
* Linked list where the maximum twin sum occurs in the first or last pair.