# 206. Reverse Linked List

**Topic:** Linked List\
**Difficulty:** Easy

## Problem Statement

Given the `head` of a singly linked list, reverse the list, and return *the reversed list*.

---

## Solution (Python)

```python
class Solution(object):
    def reverseList(self, head):
        previous = None
        current = head
        
        while current:
            nextNode = current.next
            current.next = previous
            previous = current
            current = nextNode
            
        return previous
```

---

## General Explanation

We are given the `head` of a linked list and asked to reverse the list and return the new head. To solve this efficiently in-place, I went with the **iterative approach** using three pointers: `previous`, `current`, and `nextNode`.

1. **Initialization:** Set `previous` to `None` (since the original head will become the last node in the reversed list and point to `None`). Set `current` to `head` to start at the first node.
2. **Traversal & Re-linking:** Enter a `while` loop that continues as long as `current` is not `None`. Inside the loop:
   * Store `current.next` into `nextNode` so we don't lose access to the rest of the list when changing the link.
   * Reverse the current node's pointer by setting `current.next = previous`.
   * Move `previous` one step forward to `current`.
   * Move `current` one step forward to `nextNode`.
3. **Return:** Repeat this process until the end of the list is reached. When the loop finishes, `current` will be `None` and `previous` will point to the new head of the reversed list. Return `previous`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$, where $n$ is the number of nodes in the linked list. We visit each node exactly once while reversing the links.
* **Space Complexity:** $O(1)$, as we only use three pointer variables (`previous`, `current`, and `nextNode`) and modify the existing links in place without creating any additional linked list.

---

## Edge Cases

* Empty linked list.
* Linked list with just one node.
* Linked list with two nodes.
* Linked list with multiple nodes.