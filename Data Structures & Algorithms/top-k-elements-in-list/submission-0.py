class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        collective_dict = {}
        for i in range(len(nums)):
            if nums[i] in collective_dict:
                collective_dict[nums[i]] = collective_dict.get(nums[i],0) + 1
            else:
                collective_dict[nums[i]] = 1
        sorted_collective = sorted(collective_dict, key=collective_dict.get, reverse=True)
        return sorted_collective[:k]


        