class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # sliding window
        left = best = maxFreq = 0
        count = defaultdict(int)
        for right, ch in enumerate(s):
            count[ch] += 1
            maxFreq = max(maxFreq, count[ch])
            # 윈도우 길이 - 윈도우 안 최빈 글자 개수 <= k (유효한 윈도우)
            while (right - left + 1) - maxFreq > k:
                count[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)

        return best
