# Given an integer array nums and an integer k, return the k most frequent elements.
# You may return the answer in any order.

# Example 1:

# Input: nums = [1,1,1,2,2,3], k = 2

# Output: [1,2]

# Example 2:

# Input: nums = [1], k = 1

# Output: [1]

# Example 3:

# Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2

# Output: [1,2]

import heapq

class Solution(object):
    def topKFrequent(self, nums, k):
        dicd = {}
        h = []
        res = []
        for x in nums:
            dicd[x] = dicd.get(x, 0)+1 # nums ke sare numbers ko nayi dictionary me
# key[x] yani number aur sath vo kitni bar aaya hai uski freq yani value ke sath
# append kar dita
        for freq, num in dicd.items(): #dictionary ke ab sare item ke freq yani count
# aur jo hamara x tha yani nums ke number usko hum 
            heapq.heappush(h, (freq, num)) # heap queue me push kar denge pahle frq fir
# value 
            if len(h) > k: # agar freq k value ho jaye to overflow ko hatana 
                heapq.heappop(h) # comparison karke extra ko pop kar do
        while h: # jabtak h bhara hai 
            freq, num = heapq.heappop(h) # freq ko hatate jana hai bas num ko chhodna last
# num
            res.append(num)# aur jo num hai usko res jo output denge usme dal do

        return res # last me retun kar do output ko
nums = [1,2,1,2,1,2,3,1,3,2]
k = 2
ans = Solution().topKFrequent(nums, k)
print(ans)

class Solution(object):
    def topKFrequent(self, nums, k):
        d = {}
        h = []
        res = []
        for x in nums:
            d[x] = d.get(x, 0)+1
        for freq, num in d.items():
            heapq.heappush(h, (freq, num))
            if len(h) > k:
                heapq.heappop(h)
        while h:
            freq, num = heapq.heappop(h)
            res.append(num)
        return res
