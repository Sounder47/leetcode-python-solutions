# LeetCode 141 - Linked List Cycle
# Difficulty: Easy
# Approach: Floyd's Cycle Detection Algorithm
# Time Complexity: O(n)
# Space Complexity: O(1)

from typing import Optional


class Solution:
    def hasCycle(self, head: Optional["ListNode"]) -> bool:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True

        return False