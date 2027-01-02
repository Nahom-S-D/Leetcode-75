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
