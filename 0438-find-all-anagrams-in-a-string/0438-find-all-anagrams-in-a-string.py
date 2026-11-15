class Solution(object):
    def findAnagrams(self, s, p):
        if len(p)>len(s):
            return []
        char_freq={}
        window_freq={}
        result=[]
        for ch in p:
            char_freq[ch]=char_freq.get(ch,0)+1
        for i in range(len(p)):
            window_freq[s[i]]=window_freq.get(s[i],0)+1
        if char_freq==window_freq:
            result.append(0)
        for right in range(len(p),len(s)):
            outgoing=s[right-len(p)]
            window_freq[outgoing]-=1
            if window_freq[outgoing]==0:
                del window_freq[outgoing]
            incoming=s[right]
            window_freq[incoming]=window_freq.get(incoming,0)+1
            if char_freq==window_freq:
                result.append(right-len(p)+1)
        return result
