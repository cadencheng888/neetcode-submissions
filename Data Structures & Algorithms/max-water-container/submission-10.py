class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #            0. 1. 2. 3. 4  5
        # heights = [0, 7, 5, 3, 9, 2] => 21
        # left = 0, right = 5
        # currentWater = 5 * 0 = 0
        # left = 1, right = 5
        # currentWater = (5 - 1) * min(2, 7) = 8, maxWater = 8
        # left = 1, right = 4
        # currentWtaer = (4 - 1) * min(7,9) = 21, maxWater = 21
        # left = 2, right = 4
        # currentWater = (2) * min(5,9) = 10
        # left = 3, right = 4
        # currentWtaer = (1) * min(3,9) = 3

        #            0. 1. 2.   3.  4  5
        # heights = [0, 7, 50, 100, 7, 2] => 50
        # left = 1, right = 4, maxWater = 21
        # left = 2, right = 4, water = (4 - 2) * min(7, 50) = 14
        #

        left, right = 0, len(heights) - 1
        maxWater = 0

        while left < right:
            leftHeight = heights[left]
            rightHeight = heights[right]
            currentWater = (right - left) * min(leftHeight, rightHeight)
            maxWater = max(maxWater, currentWater)
            if leftHeight <= rightHeight:
                left += 1
            else:
                right -= 1
        return maxWater
