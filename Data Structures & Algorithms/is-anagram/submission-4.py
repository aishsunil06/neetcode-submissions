class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hash_s = {}
        hash_t = {}
        for i in range(len(s)):
            char = s[i]
            if char not in hash_s:
                hash_s[char] = 0
            hash_s[char] += 1

            char = t[i]
            if char not in hash_t:
                hash_t[char] = 0
            hash_t[char] += 1
        
        for char in s:
            if char not in hash_t:
                return False
                
            if hash_s[char] != hash_t[char]:
                return False
        
        return True

            