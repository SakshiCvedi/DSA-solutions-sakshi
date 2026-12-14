"""
Key Insight - Use Counter to convert array into dictionary keys and their count as value.
                Use Counter's most_common method to find top k recurring elements and store them in an array.

Time - O(n log(n)) Space - O(n)
"""


def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter
        nums_new = Counter(nums)
        ans = nums_new.most_common(k)
        res=[]
        for arr in ans:
            res.append(arr[0])
        return(res)


 # APPROACH 2 (O(n) - Time Complexity)
 # Key Insight - Use bucket sort to put each elemnt in bucket of its count. then iterate bucket array from last to k to find most common k elements.

def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter
        count = Counter(nums)
        bucket = [[] for i in range(len(nums)+1)]
        for key, value in count.items():
            bucket[value].append(key)
        ans=[]

        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                ans.append(j)
                if(len(ans)==k):
                    return ans
        return ans