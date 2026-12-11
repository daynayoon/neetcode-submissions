class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # solve in O(n) -> read the array once
        n = len(nums)
        res = [1] * n

        # prefix is the mult of all left side of i
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        # suffix is the mult of all right side of i
        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res