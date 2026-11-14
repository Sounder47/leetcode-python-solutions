class Solution(object):
    def checkInclusion(self, s1, s2):
        if len(s1)>len(s2):
            return False
        char_freq={}
        char_freq2={}
        for ch in s1:
            char_freq[ch]=char_freq.get(ch,0)+1
        for i in range(len(s1)):
            char_freq2[s2[i]]=char_freq2.get(s2[i],0)+1
        if char_freq==char_freq2:
            return True
        for right in range(len(s1),len(s2)):
            outgoing=s2[right-len(s1)]
            char_freq2[outgoing]-=1
            if char_freq2[outgoing]==0:
                del char_freq2[outgoing]
            incoming=s2[right]
            char_freq2[incoming]=char_freq2.get(incoming,0)+1
            if char_freq==char_freq2:
                return True
        return False
