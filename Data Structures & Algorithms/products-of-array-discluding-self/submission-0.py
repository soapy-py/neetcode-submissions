class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_sum = [1] * len(nums)
        suffix_sum = [1] * len(nums)
        for i in range(1, len(nums)):
            prefix_sum[i] = prefix_sum[i-1] * nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            suffix_sum[i] = suffix_sum[i+1] * nums[i+1]

        answer = []
        for i in range(len(nums)):
            answer.append(prefix_sum[i] * suffix_sum[i])
        
        return answer



            
       # start at the last position, stop before −1 (so 0 is the last one included), and step by −1.