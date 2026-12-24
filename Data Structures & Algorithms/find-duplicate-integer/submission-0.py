class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        nums = sorted(nums)
        prev = nums[0]
        for i in range(1, len(nums)):
            if nums[i] == prev:
                return prev
            prev = nums[i]

        return None