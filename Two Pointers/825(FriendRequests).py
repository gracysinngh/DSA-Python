# LeetCode 825
# Friend Requests
# Medium

from ast import List
class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        ages.sort()

        left,right=0,0

        req=0
        for i in range(len(ages)):
            if ages[i]<15:
                continue
            while ages[left]<=0.5*ages[i]+7:
                left+=1
            while right+1<len(ages) and ages[right+1]<=ages[i]:
                right+=1
            req+=right-left
        return req   
        
# Time Complexity: O(nlogn)
# Space Complexity: O(1)