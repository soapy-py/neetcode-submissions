class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        collective_dict = {}
        for i in range(len(nums)):
            collective_dict[nums[i]] = collective_dict.get(nums[i],0) + 1
        buckets = []
        for _ in range(len(nums) + 1):
            buckets.append([])

        for num, c in collective_dict.items():
            buckets[c].append(num)
        
        result = []
        for i in range(len(buckets) - 1, -1, -1):      
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result

    
        # 1. count: you already have this 
# 2. make the empty shelves, then put each number on shelf[its count]
# 3. walk from the last shelf down to 0, adding numbers to a result list; range(len(buckets) - 1, -1, -1)
#    stop and return as soon as the result has k numbers


        