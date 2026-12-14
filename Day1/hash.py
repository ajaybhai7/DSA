# Searching a Number in a Bucket
class Solution(object):
    def Findnum(self, nums, search):
        hashmap = {}
        for i, num in enumerate(nums):
            hashmap[num] = hashmap.get(num, 0)+1
        if search in hashmap:
            return {f"{search}": hashmap[search]}
        return {f"{search}": 0}
str1 = ['a', 'b', 's', 's', 'r', 'c']
search = (input("Enter a number to find in hashmap: "))
ans = Solution().Findnum(str1, search)
print(ans)

# Searching Char in A Bucket or in a storage

