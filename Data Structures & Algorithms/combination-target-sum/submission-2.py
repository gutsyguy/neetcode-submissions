class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = set()
        n = len(nums)

        def backtrack(i, curr, total):
            if total == target:
                res.add(tuple(curr.copy()))
                return 
            
            if total > target or i >= n:
                return 
            else:
                curr.append(nums[i])
                backtrack(i, curr, total + nums[i])
                curr.pop()
                backtrack(i + 1, curr, total)

        backtrack(0, [], 0)
        return list(res)