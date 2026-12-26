class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sequence_set = set(nums)
        longest = 0
        for x in sequence_set:
            if x-1 not in sequence_set:
                length = 1
                while x + length in sequence_set:
                    length +=1
                longest = max(longest,length)
        return longest