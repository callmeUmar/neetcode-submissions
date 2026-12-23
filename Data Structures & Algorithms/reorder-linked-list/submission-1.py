class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. find the middle
        s, f = head, head
        while f and f.next:
            s = s.next
            f = f.next.next

        # 2. cut and reverse the second half
        second = s.next
        s.next = None

        prev = None
        curr = second
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        # 3. merge by alternating
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2