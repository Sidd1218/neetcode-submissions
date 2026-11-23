class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        last_seen = {}
        max_len = 0

        while r < len(s):

            if s[r] in last_seen:

                l = max(l, last_seen[s[r]] + 1)
            
            last_seen[s[r]] = r 
            length = r - l + 1

            max_len = max(length, max_len)

            r += 1

        return max_len