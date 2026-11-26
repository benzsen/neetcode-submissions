class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, vals):
            if i > len(nums) - 1:
                res.append(vals)
                return
            
            addVals = list(vals)
            addVals.append(nums[i])

            dfs(i + 1, addVals)
            dfs(i + 1, vals)
            
        
        dfs(0, [])
        return res

            
