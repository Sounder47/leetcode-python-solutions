class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        diff=[0]*(len(s)+1)
        for start,stop,di in shifts:
            if di==1:
                value=1
            else:
                value=-1
            diff[start]+=value
            diff[stop+1]-=value
        running=0
        ans=[]
        for i in range(len(s)):
            running+=diff[i]
            new_char=chr((ord(s[i])-ord('a')+running)%26+ord('a'))
            ans.append(new_char)
        return ''.join(ans)