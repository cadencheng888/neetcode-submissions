class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}
        for i in range(len(nums)):
            num = nums[i]
            num_needed = target - num
            if num_needed in nums_dict:
                return [nums_dict[num_needed], i]
            nums_dict[num] = i
