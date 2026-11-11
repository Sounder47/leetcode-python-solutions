class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        """
        :type nums: List[int]
        :type goal: int
        :rtype: int
        """
        prefix_count = {0: 1}
        count=0
        current_prefix=0
        for num in nums:
            current_prefix+=num
            needed=current_prefix-goal
            count += prefix_count.get(needed, 0)
            prefix_count[current_prefix] = prefix_count.get(current_prefix, 0) + 1
        return count
