"""
234. Palindrome Linked List

Given the head of a singly linked list, return true if it is a palindrome or false otherwise.

Example 1:
Input: head = [1,2,2,1]
Output: true

Example 2:
Input: head = [1,2]
Output: false
 
Constraints:
The number of nodes in the list is in the range [1, 105].
0 <= Node.val <= 9

Follow up: Could you do it in O(n) time and O(1) space?

"""

import collections
from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
        
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # 주어진 리스트가 비었거나 한 칸짜리인 경우
        if not head or not head.next:
            return True

        deque = collections.deque()
        node = head

        # 데크에 리스트의 모든 value를 저장
        while node is not None:
            
            # 제한조건 확인
            if not (0 <= node.val <= 9):
                raise ValueError("Constraint Error!")
            else:
                deque.append(node.val)            
            node = node.next
        
        # 제한조건 확인
        if not (1 <= len(deque) <= 10**5):
            raise ValueError("Constraint Error!")

        # 데크의 맨 앞 원소와 맨 뒤 원소 비교
        while len(deque) > 1:
            if deque.popleft() != deque.pop():
                return False
        
        return True

        