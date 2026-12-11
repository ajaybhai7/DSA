# nums = [1, 2, 4, 2]
# s = set()
# for x in nums:
#     if x in s:
#         print("False")
#         break
#     else:
#         s.add(x)
# print(s)
# s = "anagram"
# t = "nagarma"
# s1 = {}
# s2 = {}
# if len(s) != len(t):
#     print("False")
# # for x, y in zip(s, t):
# #     s1[x] = s1.get(x, 0)+1
# #     s1[y] = s1.get(y, 0)-1
# # print(all(v == 0 for v in s1.values()))

nums = [3,2,4]
target = 6
j = len(nums)-1
i = 0
while True:
    need = nums[i]+nums[j]
    if i==j:
        i +=1
        j = len(nums)-1
    elif need == target:
        print([i, j])
        break
    elif need != target:
        j -=1