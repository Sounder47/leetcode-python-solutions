class Solution:
    def replaceDigits(self, s: str) -> str:
        char=list(s)
        for i in range(1,len(char),2):
            char[i]=chr(ord(char[i-1])+int(char[i]))
        return "".join(char)