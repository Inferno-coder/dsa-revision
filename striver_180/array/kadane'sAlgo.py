import sys
class Solution:
     mini = -sys.maxsize - 1
     def maxSubArray(self, nums: list[int]) -> int:
        sum=0
        maxi=nums[0]
        for num in nums:
            if sum<0:
                sum=0
            sum+=num
            maxi=max(sum,maxi)
        return maxi
