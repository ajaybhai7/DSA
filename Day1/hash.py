# Searching a Number in a Bucket
class Solution(object):
    def Findnum(self, nums, search):
        hashmap = {}
        for i, num in enumerate(nums):
            hashmap[num] = hashmap.get(num, 0)+1
        if search in hashmap:
            return {f"{search}": hashmap[search]}
        return {f"{search}": 0}
str1 = [1, 3, 5, 23, 3, 5, 2, 4, 3, 5, 2, 1, 6, 8, 9, 6, 7, 10, 2, 3, 2, 5, 2, 4]
search = int(input("Enter a number to find in hashmap: "))
ans = Solution().Findnum(str1, search)
print(ans)

# Searching a Char in Bucket
class Solution(object):
    def searchchar(self, nums, search):
        dumpdict = {}
        for i, num in enumerate(nums):
            dumpdict[num] = dumpdict.get(num, 0)+1
        if search in dumpdict:
            return {f"{search}": dumpdict[search]}
        return {f"{search}": 0}
str1 = ['a', 'b', 's', 's', 'r', 'c', 'a', 'd', 'b', 'b']
search = (input("Enter a number to find in hashmap: "))
ans = Solution().searchchar(str1, search)
print(ans)