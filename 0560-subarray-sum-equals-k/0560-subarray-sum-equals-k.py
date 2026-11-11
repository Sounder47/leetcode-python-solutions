class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        count = 0
        current_prefix = 0
        prefix_count = {0: 1}
        for num in nums:
            current_prefix+=num
            needed = current_prefix-k
            count += prefix_count.get(needed, 0)
            prefix_count[current_prefix] = prefix_count.get(current_prefix, 0) + 1
        return count
