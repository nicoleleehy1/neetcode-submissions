class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for firstIndex in range(len(nums) - 2):
            sumNeeded = 0 - nums[firstIndex] #sum needed to add to firstNum
            for secondIndex in range(firstIndex + 1, len(nums)):
                if (sumNeeded - nums[secondIndex]) in nums[secondIndex+1:]:
                    new = [nums[firstIndex], nums[secondIndex], sumNeeded - nums[secondIndex]]
                    if new not in res:
                        res.append(new)
        return res


            
        