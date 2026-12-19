class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sorted_dict = {}
        for i in range(len(nums)):
            sorted_dict[nums[i]] = sorted_dict.get(nums[i],0) +1 
            if sorted_dict[nums[i]] > 1:
                return True
        return False 
        
        