class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_prem = 0
        count = 0
        for i in range(len(nums)):
            if nums[i]==1:
                count+=1
                max_prem=max(max_prem,count)
            else:
                count = 0
        return max_prem
        