# LeetCode 876 - Middle of the Linked List
# Difficulty: Easy
# Approach: Fast and Slow Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)

from typing import Optional


class Solution:
    def middleNode(self, head: Optional["ListNode"]) -> Optional["ListNode"]:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow