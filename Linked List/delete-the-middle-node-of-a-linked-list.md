# 2095. Delete the Middle Node of a Linked List

**Topic:** Linked List\
**Difficulty:** Medium

## Problem Statement

You are given the `head` of a linked list. **Delete** the **middle node**, and return the `head` of the modified linked list.

The **middle node** of a linked list of size $n$ is the $\lfloor n / 2 \rfloor$-th node from the **start** using **0-based indexing**, where $\lfloor x \rfloor$ denotes the largest integer less than or equal to $x$.

* For $n = 1, 2, 3, 4,$ and $5$, the middle nodes are $0, 1, 1, 2,$ and $2$, respectively.

---

## Solution (Python)

```python
class Solution(object):
    def deleteMiddle(self, head):
        if head.next is None:
            return None
        
        slow = head
        fast = head
        previous = None
        
        while fast and fast.next:
            previous = slow
            slow = slow.next
            fast = fast.next.next
            
        previous.next = slow.next
        return head
```

---

## General Explanation

We are given the `head` of a linked list and asked to delete the middle node and return the new list. To solve this efficiently in a single pass, I used the **slow and fast pointer** approach with three variables: `slow`, `fast`, and `previous`.

1. **Base Case:** First, check if the list has just one node (`head.next is None`). If it does, return `None` as there is nothing left after deleting the only node.
2. **Initialization:** Otherwise, initialize both `slow` and `fast` to `head`, and `previous` to `None`.
3. **Traversal:** Enter a `while` loop that continues as long as both `fast` and `fast.next` are not `None`. Inside the loop:
   * Set `previous` to the current value of `slow`.
   * Move `slow` one step forward (`slow.next`).
   * Move `fast` two steps forward (`fast.next.next`).
4. **Deletion:** When the loop finishes, `slow` points directly at the middle node and `previous` points at the node immediately before it. Delete the middle node by updating `previous.next = slow.next`.
5. **Return:** Return the `head` of the modified linked list.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, where $n$ is the number of nodes in the linked list. We traverse the linked list once using the fast and slow pointers.
* **Space Complexity:** $O(1)$, as we only use three additional pointers (`slow`, `fast`, and `previous`) irrespective of the size of the linked list.

---

## Edge Cases

* Empty linked list.
* Linked list with just one node (returns `None`).
* Linked list with two nodes (the second node at index $1$ is deleted).
* Linked list with an odd number of nodes.
* Linked list with an even number of nodes.