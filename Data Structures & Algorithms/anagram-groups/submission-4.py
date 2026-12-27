class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # groups = {}

        # for word in strs:

        #     key = "".join(sorted(word))

        #     if key not in groups:
        #         groups[key] = []
        #     groups[key].append(word)
        # return list(groups.values())

    #T(n) = O(n.k log k)
    #S(n) = O(n.k)
        
        groups = {}

        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord("a")] += 1

            key = tuple(count)
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())










