class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        numbers = {}

        for index, num in enumerate(nums):
        
            difference = target - num
        
            if difference in numbers:
                sum = [nums.index(difference), index]
                return sum
            else:
                numbers[num] = index
            continue
        
        


            
                


        