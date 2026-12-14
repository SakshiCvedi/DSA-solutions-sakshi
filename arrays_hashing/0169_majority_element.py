"""
Approach - use a counter and a temporary num variable. increment counter if element equals temp var and decrement if
            temp var not equals. if count becomes 0 for that temp var change it to next var. at last, count will become 
            positive and that time value stored in temp var is our answer. 

THIS APPROACH WORKS BECAUSE ITS MENTIONED THAT ELEMENT EXISTS GREATER THAN N//2 TIMES. SO AT LAST AFTER NULLYFYING 
ALL VALUES, ONE ELEMENT WILL LEFT.
"""

def majorityElement(self, nums: list[int]) -> int:
        count=1
        num = nums[0]
        if(len(nums)==1):
            return(num)
        for i in range(1,len(nums)):
            if(nums[i]==num):
                count+=1
            elif(nums[i]!=num):
                count-=1
            if(count==0):
                num=nums[i]
                count=1
        return(num)
        