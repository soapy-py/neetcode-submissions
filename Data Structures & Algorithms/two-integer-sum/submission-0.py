class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_set = {}
        for i in range(len(nums)):
            remainder = target - nums[i]
            if remainder in seen_set:
                return [seen_set[remainder],i]
            seen_set[nums[i]]= i
        return []


            
        
        
        
        