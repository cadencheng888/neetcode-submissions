class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # [1, 2, 0, 0] => True 
        # [1, 2, 2, 0, 0] => True because 

        goal = len(nums) - 1
        for i in range(len(nums) - 2, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        return goal == 0