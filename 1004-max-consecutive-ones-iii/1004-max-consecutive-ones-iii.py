class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        left=0
        right=0
        zero_count=0
        max_length=0
        while right<len(nums):
            if nums[right]==0:
                zero_count+=1
            while zero_count>k:
                if nums[left]==0:
                    zero_count-=1
                left+=1
            window_size=right-left+1
            if max_length<window_size:
                max_length=window_size
            right+=1
        return max_length
