from heapq import heappush,heappop
class Solution:
    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
        s=tuple(nums)
        t=tuple(sorted(nums))
        q=[(0,s)]
        dist={s:0}
        while q:
            d,a=heappop(q)
            if a==t:
                return d
            if d!=dist[a]:
                continue
            for k,c in zip(pre,cost):
                b=a[:k][::-1]+a[k:]
                nd=d+c
                if nd<dist.get(b,float('inf')):
                    dist[b]=nd
                    heappush(q,(nd,b))
        return -1