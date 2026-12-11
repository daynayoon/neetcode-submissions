class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # O(n)
        longest = 0
        # 조회를 O(1)로 만듦
        s = set(nums)
        for n in s:
            # to reduce 중복 계산, 처음 시작 부분을 n-1이 없으면, 으로 잡음
            if n - 1 not in s:
                length = 1
                while n + length in s:
                    length += 1
                longest = max(longest, length)

        return longest