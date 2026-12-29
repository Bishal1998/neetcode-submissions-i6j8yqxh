class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for c in strs:
            count = [0] * 26
            key = "".join(sorted(c))

            if key not in groups:
                groups[key] = []
            groups[key].append(c)
        return list(groups.values())
            
        