class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for c in strs:
            count = [0] * 26
            for ch in c:
                count[ord(ch) - ord('a')] += 1
            # key = "".join(sorted(c))
            key = tuple(count)
            

            if key not in groups:
                groups[key] = []
            groups[key].append(c)
        return list(groups.values())
            
        