class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        val1=0
        val2=0
        for i in nums:
            val=abs(i)
            if val>val1:
                val2=val1
                val1=val
            elif val>val2:
                val2=val
        return val1*val2*(10**5)