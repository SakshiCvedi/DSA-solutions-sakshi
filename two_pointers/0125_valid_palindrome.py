# APPROACH - using two pointers. start from 0 and last index. Time Complexity - O(n/2) Space - O(1)

def isPalindrome(self, s: str) -> bool:
        i,j=0,len(s)-1
        while(i<j):
            while(i<j and not s[i].isalnum()):
                i+=1
            while(j>i and not s[j].isalnum()):
                j-=1
            if(s[i].lower()==s[j].lower()):
                i+=1
                j-=1
            else:
                return False
        return True