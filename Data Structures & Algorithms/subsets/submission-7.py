class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        # nums = [1, 2, 3]
        # path = [], result = [[]]
        # i = 0, start = 0 path.append(nums[0]), dfs([1], 1), i = 1, 
        # dfs([1], 1) result = [[],[1]] path.append(nums[1]), dfs([1,2],2), path = []
        # dfs([1,2],2) result = [[],[1],[1,2]] path.append(nums[2]) dfs([1,2,3]), path = [1]
        # dfs([1,2,3],3) result = [[],[1],[1,2],[1,2,3]], path = [1,2]

        # 

        path = []
        result = []
        def dfs(path, start):
            result.append(path.copy())
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(path, i + 1)
                path.pop()

        dfs(path, 0)
        return result