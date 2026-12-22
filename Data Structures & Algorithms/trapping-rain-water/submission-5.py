class Solution:
    def trap(self, height: List[int]) -> int:

        # 0  1  2   3  4  
        # 12, 6, 4, 0, 12 ==> 26, l = 0, r = 4
        # after iteration 1: r = 3, rightMax = 12, water = 12
        # after iteration 2: r = 2, rightMax = 12, water = 20
        # after iteration 3: r = 1, rightMax = 12, water = 26

        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        water = 0
        while l < r:
            if leftMax < rightMax:
                l += 1
                leftMax = max(leftMax, height[l])
                water += leftMax - height[l]
            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                water += rightMax - height[r]
        return water