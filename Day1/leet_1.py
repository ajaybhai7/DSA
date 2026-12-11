# # In place reverse In-Place Reverse: 
# # Given arr = [1, 2, 3, 4, 5], reverse it without arr[::-1] or .reverse(),
# # using left, right swap (arr[left], arr[right] = arr[right], arr[left])

# # SOLUTION
# arr = [1, 2, 3, 4, 5]
# left = 0
# right = len(arr)-1
# while left < right:
#     arr[left], arr[right] = arr[right], arr[left]
#     left +=1
#     right -=1
# print(arr)


# # Fixed Window Sum (k = 3): Given nums = [2, 1, 5, 1, 3, 2],
# # find the maximum sum of any 3 consecutive elements (9, from [5, 1, 3]).
# nums = [2, 1, 5, 1, 3, 2]
# left = 0
# k = 3
# mx_sum = 0 # Currently Max sum is 0 
# curr_sum = 0 
# for right in range(len(nums)):
#     curr_sum += nums[right] # adding nums[right] in current sum
#     if right - left + 1 == k: # 
#         mx_sum = max(curr_sum, mx_sum)
#         curr_sum -= nums[left]
#         left+=1
        
# print(mx_sum)

# s = "amanaplanacanalpanama"

# a = s[::-1]

# if a == s:
#     print("palindrome")
# elif a == " " and a == "":
#     print("Empty")
# else:
#     print("not palindrome")


class Solution(object):
    def MaxSomeSubarray(self, nums, k):
        curr_sum = 0
        max_sum = 0
        left = 0
        for right in range(len(nums)):
            curr_sum +=nums[right]
            if right - left + 1 == k:
                max_sum = max(curr_sum, max_sum)
                curr_sum = curr_sum - nums[left]
                left +=1
        return max_sum
arr = [1, 2, 3, 4, 5]
k = 2
ans = Solution().MaxSomeSubarray(arr, k)
print(ans)
