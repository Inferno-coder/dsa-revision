class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c1 = c2 = 0
        num1 = num2 = None
        for num in nums:
            if num1 == num:
                c1+=1
            elif num2 == num:
                c2+=1
            elif c1 ==0:
                num1=num
                c1=1
            elif c2==0:
                num2=num
                c2=1
            else:
                c1-=1
                c2-=1
    
        res=[]
        for num in (num1,num2):
            if num is not None and nums.count(num) > len(nums) // 3:
                if num not in res:
                    res.append(num)
        
        return res
