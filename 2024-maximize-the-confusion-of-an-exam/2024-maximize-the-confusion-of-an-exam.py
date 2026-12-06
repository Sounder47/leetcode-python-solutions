class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        left=0
        best=0
        counts={'T':0, 'F':0}
        for right in range(len(answerKey)):
            counts[answerKey[right]]+=1
            while (right-left+1)-max(counts['T'],counts['F'])>k:
                counts[answerKey[left]]-=1
                left+=1
            best=max(best,right-left+1)
        return best