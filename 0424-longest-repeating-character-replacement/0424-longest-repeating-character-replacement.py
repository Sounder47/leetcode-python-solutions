class Solution(object):
    def characterReplacement(self, s, k):
        left=0
        right=0
        max_length=0
        char_count={}
        max_freq=0
        while right<len(s):
            char_count[s[right]]=char_count.get(s[right],0) +1
            max_freq=max(max_freq,char_count[s[right]])
            while (right-left+1)-max_freq>k:
                char_count[s[left]]-=1
                left+=1
            window_size=right-left+1
            if window_size>max_length:
                max_length=window_size
            right+=1
        return max_length
