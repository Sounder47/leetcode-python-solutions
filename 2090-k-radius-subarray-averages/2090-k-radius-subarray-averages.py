class Solution:
    def getAverages(self, nums: list[int], k: int) -> list[int]:
        n=len(nums)
        avgs=[-1]*n
        window=sum(nums[:2*k])
        for i in range(k,n-k):
            window+=nums[i+k]
            avgs[i]=window//(2*k+1)
            window-=nums[i-k]
        return avgs