class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left=1
        right=max(nums)
        while left<right:
            mid=(right+left)//2
            total_sum=sum((num + mid - 1) // mid for num in nums)
            if total_sum<=threshold:
                right=mid
            else:
                left=mid+1
        return left