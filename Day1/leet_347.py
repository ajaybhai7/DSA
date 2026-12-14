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

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # Step 1: Har number ki frequency gino
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        # Example ke liye: count = {1: 3, 2: 2, 3: 1}

        # Step 2: Min-Heap banao (size hamesha <= k rakhenge)
        minh = []
        for num, freq in count.items():
            # (freq, num) daalo -> Python pehli value (freq) dekh kar chhota upar rakhega
            heapq.heappush(minh, (freq, num))

            # Jaise hi size k se bada ho, sabse KAM frequency wala bahar nikal do
            if len(minh) > k:
                heapq.heappop(minh)

        # Step 3: Ab heap mein sirf top k sabse zyada freq wale pairs bache hain
        res = []
        while minh:
            freq, num = heapq.heappop(minh)  # tuple se freq aur num alag kiye
            res.append(num)                  # answer mein sirf num daalna hai
        return res
nums = [1,2,1,2,1,2,3,1,3,2]
k = 2
ans = Solution().topKFrequent(nums, k)
print(ans)