class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_prod = [1] * len(nums)
        suffix_prod = [1] * len(nums)

        for i in range(1,len(nums)):
            prefix_prod[i] =  prefix_prod[i-1] * nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            suffix_prod[i] = suffix_prod[i+1] * nums[i+1]

        prod_list = []
        for i in range(len(nums)):
            prod = prefix_prod[i] * suffix_prod[i]
            prod_list.append(prod)

        return prod_list

            
       # start at the last position, stop before −1 (so 0 is the last one included), and step by −1.