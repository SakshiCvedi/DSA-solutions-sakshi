def productExceptSelf(self, nums):
        n=len(nums)
        ans=[1]*n
        pm=nums[0]
        for i in range(1,n):
            ans[i]=pm
            pm=pm*nums[i]
        sm=nums[n-1]
        for j in range(n-2,-1,-1):
            ans[j]=sm*ans[j]
            sm=sm*nums[j]
        return ans
        