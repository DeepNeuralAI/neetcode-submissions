class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        last = 1
        i = 1

        while i < len(nums):
            if nums[i] == nums[i - 1]:
                i += 1
            else:
                nums[last] = nums[i]
                last += 1
                i += 1
        
        return last

        

        