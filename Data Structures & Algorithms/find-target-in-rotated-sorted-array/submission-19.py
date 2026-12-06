class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while r >= l:
            m = (l + r) // 2
            if nums[m] == target:
                return m
            elif target >= nums[l] and nums[l] > nums[m]:
                r = m - 1
            elif target > nums[m] and nums[m] > nums[l]:
                l = m + 1
            elif nums[l] >= target and target > nums[m]:
                l = m + 1
            elif nums[l] > nums[m] and nums[m] > target:
                r = m - 1
            elif nums[m] > target and target >= nums[l]:
                r = m - 1
            else:
                l = m + 1
        return -1

# t >= l > m
# t > m > l
# l >= t > m
# l > m > t
# m > t >= l
# m > l >= t
