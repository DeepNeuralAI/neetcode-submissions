class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1
        res = n

        while l <= r:
            m = (l + r) // 2
            candidate = nums[m]
            if candidate == target:
                return m

            if candidate < target:
                l = m + 1
            else:
                res = min(res, m)
                r = m - 1
    
        return res
