"""
LeetCode 217 - Contains Duplicate (Easy)
Pattern - hashset
Time - O(n) Space -O(n)
"""


def containsDuplicate(self, nums: list[int]) -> bool:
        # APPROACH 1
        # n = len(nums)
        # if(n==1):
        #     return False
        # nums.sort()
        # for i in range(1,n):
        #     if(nums[i]==nums[i-1]):
        #         return True
        # return False

        # APPROACH 2

        # n=len(nums)
        # nums2 = set(nums)
        # if(n==len(nums2)):
        #     return False
        # return True

        seen =set()
        for n in nums:
            if(n in seen):
                  return True
            seen.add(n)
        return False