# Question 14: Merge k Sorted Lists
# Question
# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order. Merge all the
# linked-lists into one sorted linked-list and return it.
# Constraints: k == lists.length, 0 <= k <= 10⁴ , 0 <= lists[i].length <= 500, -10⁴
# <= lists[i][j] <= 10⁴ , total nodes ≤ 10⁴ .
# Example 1: lists = [[1,4,5],[1,3,4],[2,6]] → [1,1,2,3,4,4,5,6]
# Example 2: lists = [[4,5],[1,6]] → [1,4,5,6]

import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next






def mergeKLists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))

     dummy = ListNode(0)
     curr = dummy
     while heap:
         val, i, node = heapq.heappop(heap)
         curr.next = node
         curr = curr.next
         if node.next:
             heapq.heappush(heap, (node.next.val, i, node.next))

     return dummy.next
