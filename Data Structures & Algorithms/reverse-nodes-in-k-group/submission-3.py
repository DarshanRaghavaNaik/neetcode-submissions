# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        cur = head
        res = []
        while cur:
            res.append(cur.val)
            cur = cur.next
        l = 0
        r = k - 1
        while r < len(res):
            i = l
            j = r
            while i < j:
                res[i], res[j] = res[j], res[i]
                i += 1
                j -= 1
            l += k
            r += k 
        dummy = ListNode()
        tail = dummy
        for num in res:
            tail.next = ListNode(num)
            tail = tail.next
        return dummy.next


        