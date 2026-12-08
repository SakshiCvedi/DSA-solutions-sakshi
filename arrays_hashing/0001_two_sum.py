"""
Key Insight - use hashmap to store elements and in every iteration check if (target-value) is present in dict or not
Time - O(n) Space - O(n)
"""

def twoSum(self, nums: list[int], target: int) -> list[int]:
        dicts = {}
        for i in range(len(nums)):
            if((target-nums[i]) in dicts):
                return(sorted([i,dicts[target-nums[i]]]))
            dicts[nums[i]]=i