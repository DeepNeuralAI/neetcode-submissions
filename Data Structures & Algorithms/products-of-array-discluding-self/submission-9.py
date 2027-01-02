class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Prefix-Product & Suffix-Product
        if not nums:
            return []
        
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        
        for i in range(1, n):
            prefix[i] = nums[i - 1] * prefix[i - 1]
            suffix[n - i - 1] = suffix[n - i] * nums[n - i]
        
        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = prefix[i] * suffix[i]
        
        return res
        

        

        