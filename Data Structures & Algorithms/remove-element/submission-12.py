class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        last = 0
        for i, num in enumerate(nums):
            if num != val:
                nums[last] = num
                last += 1
        
        return last
        