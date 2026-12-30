class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        maxi=0
        for num in nums:
            if count==0:
                maxi=num
            if num==maxi:
                count+=1
            else :
                count-=1
        return maxi
