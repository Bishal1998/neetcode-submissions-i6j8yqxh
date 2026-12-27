class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # hashmap = {}

        # for num in nums:

        #     if num in hashmap:
        #         return True
            
        #     hashmap[num] = 1
        # return False

        hashset = set()

        for num in nums:

            if num in hashset:
                return True
            
            hashset.add(num)
        return False
        