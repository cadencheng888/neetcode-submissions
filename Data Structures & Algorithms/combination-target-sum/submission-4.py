class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        # nums = [2, 5, 6, 9], target = 9
        # dfs(0) i = 0 path = [2] dfs(2) 
        # dfs(2) i = 0 path = [2,2] dfs(4)
        # dfs(4) i = 0 path = [2,2,2] dfs(6)

        result = []
        path = []

        def dfs(start, currSum):
            if currSum == target:
                result.append(path.copy())
                return
            if currSum > target:
                return
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i, currSum + nums[i])
                path.pop()
        dfs(0, 0)
        return result