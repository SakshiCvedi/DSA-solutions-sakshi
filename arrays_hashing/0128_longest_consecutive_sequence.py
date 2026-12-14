def longestConsecutive(self, nums: list[int]) -> int:

        # Approach 2 - Only a number that doesn't have its prev number in array can be a starting point. So find starting point then find longest seq. - Time - O(n)
        
        num_set = set(nums) # to remove duplicates
        longest = 0 
        for num in num_set:
            if (num-1) not in num_set:
                current=num
                count=1
                while((current+1) in num_set):
                    count+=1
                    current+=1
                longest = max(longest,count)
        return longest


        # Approach 1 - using sorting Time - O(nlog n)
        nums.sort()
        n=len(nums)
        longest=0
        count=1
        for i in range(1,n):
            if(nums[i]==nums[i-1]):
                continue
            elif(nums[i]==nums[i-1]+1):
                count+=1
            else:
                count=1
            longest=max(longest,count)
        return(longest)