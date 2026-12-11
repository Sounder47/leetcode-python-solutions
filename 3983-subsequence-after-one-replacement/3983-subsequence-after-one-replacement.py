class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        m=len(s)
        if len(s)>len(t):
            return False
        i=j=0
        for ch in t:
            if j<m and s[j]==ch or i==j:
                j+=1
            if i<m and s[i]==ch:
                i+=1
            if j==m:
                return True
        return False