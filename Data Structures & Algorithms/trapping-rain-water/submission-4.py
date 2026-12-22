class Solution:
    def trap(self, height: List[int]) -> int:

        # 0  1  2   3  4  
        # 12, 0, 4, 0, 12 ==> 8
        # after iteration 1: l = 2, water = 4, leftMax = 4
        # after iteration 2: l = 2, r = 3, water = 12, rightMax = 8
        # after iteration 3: l = 2, r = 2, water = 12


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