# 3. Longest Substring Without Repeating Characters
# Medium
# Topics
# premium lock icon
# Companies
# Hint
# Given a string s, find the length of the longest substring without
# duplicate characters.

 

# Example 1:

# Input: s = "abcabcbb"
# Output: 3
# Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" 
# are also correct answers.
# Example 2:

# Input: s = "bbbbb"
# Output: 1
# Explanation: The answer is "b", with the length of 1.
# Example 3:

# Input: s = "pwwkew"
# Output: 3
# Explanation: The answer is "wke", with the length of 3.
# Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        mx_len = 0
        ss = set()
        left = 0
        for right in range(len(s)):
            while s[right] in ss:
                ss.remove(s[left])
                left +=1
            ss.add(s[right])

            mx_len = max(mx_len, right - left + 1)
        return mx_len
s = "pwwkew"
ans = Solution().lengthOfLongestSubstring(s)
print(ans)