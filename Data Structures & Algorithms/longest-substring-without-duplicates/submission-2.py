class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        temp = ""

        for ch in s:
            while ch in temp:
                temp = temp[1:]
            temp += ch
            best = max(best, len(temp))

        return best