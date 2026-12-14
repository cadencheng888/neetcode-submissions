class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        leftProduct = [1] * length
        rightProduct = [1] * length
        result = [1] * length
        for i in range(1, length, 1):
            product = leftProduct[i - 1] * nums[i - 1]
            leftProduct[i] = product
        for i in range(length - 2, -1, -1):
            product = rightProduct[i + 1] * nums[i + 1]
            rightProduct[i] = product
        for i in range(length):
            result[i] = leftProduct[i] * rightProduct[i]
        return result