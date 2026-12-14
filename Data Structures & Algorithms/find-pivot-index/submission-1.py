class Solution:
    def pivotIndex(self, nums: List[int]) -> int:

        postfix = []
        total = 0
        for num in reversed(nums):
            total += num
            postfix.append(total)

        total = 0
        print(postfix)
        for i in range(len(nums)):
            total += nums[i]
            if total == postfix[-i - 1]:
                return i

        return -1
        
