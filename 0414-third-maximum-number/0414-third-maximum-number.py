class Solution(object):
    def thirdMax(self, nums):
        result=sorted(set(nums), reverse=True)
        if len(result)>=3:
            return result[2]
        else:
            return result[0]
