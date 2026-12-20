class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i1 = 1
        i2 = len(numbers)

        while i1 < i2:
            num_sum = numbers[i1-1] + numbers[i2-1]
            if num_sum == target:
                return [i1, i2]
            elif num_sum > target:
                i2 -=1
            else:
                i1+=1 
        return []