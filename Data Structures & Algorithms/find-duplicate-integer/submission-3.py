class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        i = 0
        j = 0
        i = nums[i]
        j = nums[j]
        j = nums[j]
        while i != j:
            i = nums[i]
            j = nums[j]
            j = nums[j]
        
        i = 0
        while i != j:
           i = nums[i]
           j = nums[j]

        return i

            

