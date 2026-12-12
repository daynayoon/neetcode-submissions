class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = defaultdict(int)
        required = len(need)
        have = 0

        left = 0
        best_len = float("inf") # start with inf cuz looking for min len
        best_start = 0

        # for는 "유효해질 때까지 확장", while은 "유효한 동안 축소하며 기록"

        for right, ch in enumerate(s):
            window[s[right]] += 1
            if ch in need and window[s[right]] == need[s[right]]:
                have += 1

            while have == required:
                # update the best len and start
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                
                # reduce the window by moving left to right
                left_ch = s[left]
                window[left_ch] -= 1
                if left_ch in need and window[left_ch] < need[left_ch]:
                    have -= 1
                left += 1
            
        if best_len == float("inf"):
            return ""
        
        return s[best_start:best_start+best_len]

                            

