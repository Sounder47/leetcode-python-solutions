class Solution:
    def decodeString(self, s: str) -> str:
        i=0
        def decode():
            nonlocal i
            res=""
            num=0
            while i<len(s):
                ch=s[i]
                if ch.isdigit():
                    num=num*10+int(ch)
                    i+=1
                elif ch.isalpha():
                    res+=ch
                    i+=1
                elif ch=='[':
                    i+=1
                    inner=decode()
                    res+=inner*num
                    num=0
                elif ch==']':
                    i+=1
                    return res
            return res
        return decode()