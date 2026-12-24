class Solution(object):
    def lengthOfLongestSubstring(self, s):
        left=0
        seen ={}
        max_length = 0

        for right in range(len(s)):

            char = s[right]

            if(char in seen and seen[char]>=left):
                left = seen[char]+1
            
            seen[char] = right

            current_length= right-left+1
            max_length = max(max_length, current_length)
        
        return max_length
