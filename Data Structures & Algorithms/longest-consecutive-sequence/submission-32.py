class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        nums_set = set(nums)
        longestSequence = 0
        for num in nums_set:
            currentSequence = 1
            if num - 1 not in nums_set:
                while num + 1 in nums_set:

                    currentSequence += 1
                    num += 1
            longestSequence = max(longestSequence, currentSequence)
        return longestSequence