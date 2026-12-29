class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        ans = []

        for k in range(len(nums) - 2):

            if k > 0 and nums[k] == nums[k-1]:
                continue

            i, j = k + 1, len(nums) - 1

            while i < j:
                total = nums[i] + nums[j] + nums[k]

                if total == 0:
                    ans.append([nums[i], nums[j], nums[k]])
                    i += 1
                    j -= 1

                    while i < j and nums[i] == nums[i - 1]:
                        i += 1 
                elif total > 0:
                    j -= 1
                else:
                    i += 1
        return ans 

        