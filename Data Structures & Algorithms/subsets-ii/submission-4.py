class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def dfs(i, vals):
            if i > len(nums) - 1:
                res.append(vals)
                return
            
            addVals = list(vals)
            addVals.append(nums[i])

            dfs(i + 1, addVals)

            while i < len(nums) -1 and nums[i] == nums[i + 1]:
                i += 1

            dfs(i + 1, vals)

        
        dfs(0, [])
        return res