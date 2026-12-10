class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        positions={}
        for i,num in enumerate(nums):
            positions[num]=i
        for old,new in operations:
            i = positions.pop(old)
            nums[i] = new
            positions[new] = i
        return nums