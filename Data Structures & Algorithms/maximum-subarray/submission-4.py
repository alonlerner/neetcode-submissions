class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = 0
        res = nums[0]

        for n in nums:
            res = max(res, current_sum + n)
            current_sum = max(0, current_sum + n)

        return res