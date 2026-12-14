class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix = []
        total = 0
        for num in nums:
            total += num
            prefix.append(total)
        
        postfix = []
        total = 0
        for num in reversed(nums):
            total += num
            postfix.append(total)

        for i in range(len(nums)):
            if prefix[i] == postfix[-i - 1]:
                return i
        return -1
        
