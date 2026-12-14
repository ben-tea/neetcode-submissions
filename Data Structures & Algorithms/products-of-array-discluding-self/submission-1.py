class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        prod = 1
        for num in nums:
            prod *= num
            prefix.append(prod)
        
        postfix = [1]
        prod = 1
        for num in reversed(nums):
            prod *= num
            postfix.append(prod)

        
        output = []
        for i in range(len(nums)):
            output.append(prefix[i] * postfix[-i - 2])
        
        return output


            
