class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        total=0
        result=[]
        for num in nums:
            total=total+num
            result.append(total)

        return result
