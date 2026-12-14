"""
Approach - Input array is sorted thats why two pointers will work. start from comparing sum of first and last ele,
            if equal return indexes, otherwise check if sum is less than target. if yes it means we need greater elements,
            so increment start for next greater value. if greater than target decrement end since we need smaller value.

Time - O(n/2)
Space - O(1)
"""


def twoSum(self, numbers: list[int], target: int) -> list[int]:
        start,end=0,len(numbers)-1
        while(start<end):
            cur_sum = numbers[start]+numbers[end]
            if(cur_sum==target):
                return([start+1,end+1])
            elif(cur_sum<target):
                start+=1
            else:
                end-=1