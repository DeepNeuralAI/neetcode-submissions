class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last = 1

        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                continue
            
            nums[last] = nums[i]
            last += 1
        
        return last
        