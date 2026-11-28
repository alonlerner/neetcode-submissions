class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        multiplier = nums[0]
        for i in range(1, len(nums)):
            res[i] *= multiplier
            multiplier *= nums[i]
        multiplier = nums[-1]
        for i in range(len(nums) - 2, -1, -1):
            res[i] *= multiplier
            multiplier *= nums[i]
        return res