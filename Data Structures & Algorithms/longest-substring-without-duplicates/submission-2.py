class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {} # key: char, val: last index
        left, best = 0, 0
        for right, ch in enumerate(s):
            # if we met the seen word: move the left pointer to seen[ch] + 1
            # seen[ch] >= left ; prevent left goes behind
            if ch in seen and seen[ch] >= left:
                left = seen[ch] + 1 
            # else: right just move. left needs to be there.
            # update seen and best
            seen[ch] = right
            best = max(best, right - left + 1)

        return best