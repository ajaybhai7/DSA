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
    def topkfrequent(self, nums, k):
        countD = {}
        for n in nums:
            countD[n] = countD.get(n, 0)+1

# Step 2: Min-Heap banao (size hamesha <= k rakhenge)
        minhp = []

# (freq, num) daalo -> Python pehli value (freq) dekh kar chhota upar rakhega
        for num, freq in countD.items():
            heapq.heappush(minhp, (freq, num))

# Jaise hi size k se bada ho, sabse KAM frequency wala bahar nikal do
            if len(minhp) > k:
                heapq.heappop(minhp)

# Step 3: Ab heap mein sirf top k sabse zyada freq wale pairs bache hain   
        topk = []
        while minhp:
            freq, num = heapq.heappop(minhp)
            topk.append(num)
        return topk