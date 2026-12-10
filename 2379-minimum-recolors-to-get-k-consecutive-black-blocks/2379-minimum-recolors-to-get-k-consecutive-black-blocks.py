class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        w=0
        for i in range(k):
            if blocks[i]=='W':
                w+=1
        m=w
        for right in range(k,len(blocks)):
            if blocks[right]=='W':
                w+=1
            if blocks[right-k]=='W':
                w-=1
            m=min(m,w)
        return m