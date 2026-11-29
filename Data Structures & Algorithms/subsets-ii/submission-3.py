class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(vals, i):
            if i > len(nums) - 1:
                res.append(vals)
                return

            addVals = list(vals)
            addVals.append(nums[i])

            dfs(addVals, i + 1)

            while i < len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1
                print(i, nums[i])

            dfs(vals, i + 1)

        dfs([], 0)
        return res