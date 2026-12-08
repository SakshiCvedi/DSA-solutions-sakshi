"""
Key Insight - use hashmap. iterate through each element, sort it and make it the key of hashmap and real string value
                as value. do it for every elemnt, sort it and find key in hashmap if present store real value under that key.
                After full iteration return hashmap values as a list.

Time - O(n*(a*log(a))) where a = length of string elements
Space - O(n)
"""

def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = {}
        ans=[]
        for st in strs:
            sortd = "".join(sorted(st))
            if(sortd in hashmap):
                hashmap[sortd].append(st)
            else:
                hashmap[sortd] = [st]
        for res in hashmap.values():
            ans.append(res)
        return ans