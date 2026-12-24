from collections import defaultdict
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        # temperatures = 30, 38, 30, 36, 35, 40, 28
        # i = 0, DC = 1, stack = [(30, 0)]
        # i = 1, DTW[0] = 1, stack = [(38, 1)], DC = 2
        # i = 2, DC = 3, stack = [(38, 1), (30, 2)]
        # i = 3, DTW
        # i = 4, 
        # i = 5, 

        daysToWarmer = [0] * len(temperatures)
        stack = []
        dayCount = 0
        for i in range(len(temperatures)):
            temperature = temperatures[i]
            while stack and stack[-1][0] < temperature:

                temp, index = stack.pop()

                daysToWarmer[index] = dayCount - index
            dayCount += 1
            stack.append((temperature, i))
        return daysToWarmer