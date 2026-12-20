from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num in nums:
            nums_dict[num] += 1
        for key, value in nums_dict.items():
            buckets[value].append(key)
        result = []
        for i in range(len(buckets) - 1, 0, -1):
            for j in range(len(buckets[i])):
                result.append(buckets[i][j])
                if len(result) == k:
                    return result
    
        return result

