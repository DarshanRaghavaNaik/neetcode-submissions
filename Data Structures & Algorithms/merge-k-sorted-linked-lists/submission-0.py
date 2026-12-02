# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists is None:
            return lists
        res = []
        for l in lists:
            cur = l
            while cur:
                res.append(cur.val)
                cur = cur.next
        res.sort()

        dummy = ListNode()
        tail = dummy
        for v in res:
            tail.next = ListNode(v)
            tail = tail.next

        return dummy.next

        