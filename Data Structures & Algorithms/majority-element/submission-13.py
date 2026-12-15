class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        if not nums:
            return -1
        
        majority_count = len(nums) / 2
        count = 0
        candidate = nums[0]

        for num in nums:
            if count == 0:
                candidate = num
            
            if num == candidate:
                count += 1
            else:
                count -= 1
            
        

        return candidate if nums.count(candidate) > majority_count else -1
        