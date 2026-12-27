# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = curr = ListNode(0)

        for i, ll in enumerate(lists):
            if ll:
                heapq.heappush(heap, [ll.val, i])

        while heap:
            val, i = heapq.heappop(heap)

            curr.next = lists[i]
            curr = curr.next

            if lists[i].next:
                lists[i] = lists[i].next
                heapq.heappush(heap, [lists[i].val, i])

        return dummy.next
        