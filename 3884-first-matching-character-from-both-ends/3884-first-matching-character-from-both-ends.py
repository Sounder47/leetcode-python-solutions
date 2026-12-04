class Solution:
    def firstMatchingIndex(self, s: str) -> int:
            left = 0
            right = len(s) - 1

            # Compare characters from both ends
            while left<=right:
                if s[left]==s[right]:
                    return left
                left+=1
                right-=1
            # Return the left index if they match
            # Otherwise move both pointers inward

            return -1