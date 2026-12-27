class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        hashmap = {}

        for char_s in s:
            hashmap[char_s] = hashmap.get(char_s, 0) + 1
        for char_t in t:
            hashmap[char_t] = hashmap.get(char_t, 0) - 1

        for count in hashmap.values():
            if count != 0:
                return False
        return True
        