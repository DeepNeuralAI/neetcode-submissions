class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Boyer-Moore Majority
        
        if not nums:
            return -1
        
        count = 0
        candidate = None
        majority_check = len(nums) / 2

        for num in nums:
            if count == 0:
                candidate = num
                count += 1
            elif num == candidate:
                count += 1
            else:
                count -= 1
            
        
        return candidate if nums.count(candidate) > majority_check else -1
           