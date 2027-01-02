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
