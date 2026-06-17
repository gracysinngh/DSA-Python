#Leetcode 93
# Restore IP Addresses
#medium

from typing import List
class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res=[]

        def backtrack(index,parts):
            if len(parts)==4:
                if index==len(s):
                    res.append(".".join(parts))
                return

            for length in range(1,4):
                if index+length>len(s):
                    break
                
                part=s[index:index+length]

                if (len(part)>1 and part[0]=="0" or int(part)>255):
                    continue
                
                parts.append(part)

                backtrack(index+length,parts)

                parts.pop()

        backtrack(0,[])
        return res
        
# Time Complexity: O(1) since the number of valid IP addresses is limited
# Space Complexity: O(1) since the number of valid IP addresses is limited