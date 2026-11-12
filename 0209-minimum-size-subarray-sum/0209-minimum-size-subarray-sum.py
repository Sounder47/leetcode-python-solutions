class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = 0
        current_sum = 0
        min_length = float('inf')
        while right < len(nums):
            current_sum+=nums[right]
            while current_sum >= target:
                window_length = right - left + 1
                if window_length < min_length:
                    min_length = window_length
                current_sum-=nums[left]
                left+=1
            right+=1

        if min_length == float('inf'):
            return 0
        else:
            return min_length
