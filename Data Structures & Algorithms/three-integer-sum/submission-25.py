class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        #. 0    1   2  3  4  5
        # [-4, -1, -1, 0, 1, 2]
        # i = 0, l = 1, r = 5
        # total = -4 + 2 -1 = -3, l = 2
        # total = -4 + 2 - 1 = -3, l = 3
        # total = -4 + 2 + 0 = -2, l = 4
        # total = -4+3 = -1, l = 5
        # i = 1, l = 2, r = 5
        # total = -1 - 1 + 2 = 0 result = [-1, -1, 2]
        # i = 2, l = 3, r = 5
        # total = -1 + 0 + 2 = 1, r = 4
        # total = -1 + 0 + 1 = 0, result = [[-1, -1, 2], [-1, 0, 1]]
        # i = 3, l = 4, r = 5
        #  0 1 2 3
        # [0,0,0,0]
        # indicies [0,1,2] form a triple, indicies[1,2,3] form a triple

        nums.sort()
        result = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            l, r = i + 1, len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total == 0:
                    result.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif total < 0:
                    l += 1
                else:
                    r -= 1

        return result
                    

                