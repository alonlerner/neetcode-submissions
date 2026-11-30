class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difToInd = {}
        for i, n in enumerate(nums):
            if n in difToInd:
                return [difToInd[n], i]
            if (target - n) not in difToInd:
                difToInd[target - n] = i