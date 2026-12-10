class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        last_seen = {}
        left = 0

        max = 0
        for right in range(len(s)):
            ch = s[right]
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            
            last_seen[ch] = right
            curr = right - left + 1

            if curr > max:
                max = curr
        
        return max