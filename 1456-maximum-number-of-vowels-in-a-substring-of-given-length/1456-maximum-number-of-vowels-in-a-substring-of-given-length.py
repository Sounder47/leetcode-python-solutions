class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        i = 0
        window_vowels = 0
        while i<k:
            if s[i] in 'aeiou':
                window_vowels+=1
            i+=1
        max_vowels=window_vowels
        while i<len(s):
            if s[i-k]  in 'aeiou':
                window_vowels-=1
            if s[i] in 'aeiou':
                window_vowels+=1
            i+=1
            if window_vowels>max_vowels:
                max_vowels=window_vowels
        return max_vowels
