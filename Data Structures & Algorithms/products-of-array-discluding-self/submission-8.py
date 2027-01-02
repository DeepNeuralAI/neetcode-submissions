class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Prefix-Product & Suffix-Product
        if not nums:
            return []
        
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        
        for i in range(1, len(nums)):
            prefix[i] = nums[i - 1] * prefix[i - 1]
        
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        
        res = [0] * len(nums)
        for i in range(len(nums)):
            res[i] = prefix[i] * suffix[i]
        
        return res
        

        

        