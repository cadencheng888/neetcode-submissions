from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}

        for i in range(len(nums)):
            num = nums[i]
            target_num = target - num

            if target_num in nums_dict:
                return [nums_dict[target_num], i]
            nums_dict[num] = i
