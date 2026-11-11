class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        total_sum=sum(nums)
        result=[]
        left_sum=0
        for num in range(len(nums)):
            right_sum=total_sum-left_sum-nums[num]
            diff=left_sum-right_sum
            result.append(abs(diff))
            left_sum=left_sum+nums[num]

        return result
