class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        count=0
        store=x^y
        while store>0:
            store=store&(store-1)
            count+=1
        return count