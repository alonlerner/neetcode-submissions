class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        s = 0

        for i in range(len(nums)):
            res = max(res, s + nums[i])
            s = max(0, s + nums[i])
        
        return res