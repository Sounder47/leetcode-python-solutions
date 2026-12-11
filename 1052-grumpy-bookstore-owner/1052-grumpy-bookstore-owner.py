class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        l,r=0,0
        cursum=0
        maxsum=0
        count=0
        for i in range(len(customers)):
            if grumpy[i]==0:
                cursum+=customers[i]
        while r<len(customers):
            if grumpy[r]==1:
                count+=customers[r]
            while r-l+1>minutes:
                if grumpy[l]==1:
                    count-=customers[l]
                l+=1
            maxsum=max(maxsum,cursum+count)
            r+=1
        return maxsum