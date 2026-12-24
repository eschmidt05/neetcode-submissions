class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        prefix = [0] * len(nums)
        postfix = [0] * len(nums)
        for i, num in enumerate(nums):
            if i == 0:
                prefix[0] = 1
            else:
                prefix[i] = prefix[i - 1] * nums[i - 1]
        
        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                postfix[i] = 1
            else:
                postfix[i] = postfix[i + 1] * nums[i + 1]

        for i in range(len(prefix)):
            output.append(prefix[i] * postfix[i])
        return output

