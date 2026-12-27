class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        s_nums = sorted(nums)
        triplets = []
        for i in range(len(s_nums)):
            x = s_nums[i]
            if i > 0 and x == s_nums[i - 1]:      # skip repeated x
                continue
            j = i + 1
            k = len(s_nums) - 1
            target = -x
            while j < k:
                total = s_nums[j] + s_nums[k]
                if total == target:
                    triplets.append([x, s_nums[j], s_nums[k]])
                    j += 1
                    k -= 1
                    while j < k and s_nums[j] == s_nums[j - 1]:   # skip repeated j
                        j += 1
                elif total < target:
                    j += 1
                else:
                    k -= 1
        return triplets