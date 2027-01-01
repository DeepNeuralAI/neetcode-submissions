class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums:
            return 0
        
        last = 0
        for i in range(len(nums)):
            if nums[i] == val:
                continue
            
            nums[last] = nums[i]
            last += 1
        
        return last
        