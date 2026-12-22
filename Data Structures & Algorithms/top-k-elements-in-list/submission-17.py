from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # nums = [2, 6, 6, 8, 8, 8]
        # nums_dict = {2:1, 6:2, 8:3}, bucket[1] = 2, bucket[2] = 6, bucket[3] = 8
        # i = 5 result = []
        # i = 4 result = []
        # i = 3 result = [8]
        # i = 2 

        bucket = [[] for _ in range(len(nums) + 1)]
        nums_dict = defaultdict(int)
        for num in nums:
            nums_dict[num] += 1

        for key, val in nums_dict.items():
            bucket[val].append(key)
        
        result = []
        for i in range(len(bucket) - 1, -1, -1):
            for value in bucket[i]:
                result.append(value)
                if len(result) == k:
                    return result
        