"""
LeetCode 242 - Valid Anagram (Easy)
Pattern: hash set
Time: O(n)  Space: O(n)
Key insight: a dictionary gives O(1) lookups, so one pass is enough
"""

def valid_anagram(s,t):

    dicts = {}
    for i in s:
        if(i in dicts):
            dicts[i]+=1
        else:
            dicts[i]=1
    for j in t:
        if(j in dicts):
            if(dicts[j]==1):
                del dicts[j]
            else:
                dicts[j]-=1
        else:
            return False
    if(len(dicts)==0):
        return True
    return False