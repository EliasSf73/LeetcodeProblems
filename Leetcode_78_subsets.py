"""LeetCode 78. Subsets
https://leetcode.com/problems/subsets/

Given a list of distinct integers, return all possible subsets (the power set).
No duplicate subsets. Any order of subsets, and of elements within a subset, is accepted.

Work one stage at a time, in order. Unimplemented stages raise
NotImplementedError and their tests are skipped.
Run: python3 -m unittest discover -s tests -p "test_p0078*" -v
"""



def subsets_recursive(nums: list[int]) -> list[list[int]]:
    """Stage 3: recursion / backtracking."""
    def helper(index=0,chosen=[]):
        if index==len(nums):
            return [chosen]
        
        return helper(index+1,chosen+[nums[index]])+helper(index+1,chosen)
        
    return helper(0,[])
    


    # raise NotImplementedError


def subsets_iterative(nums: list[int]) -> list[list[int]]:
    """Stage 8 (optional): no recursion."""
    raise NotImplementedError
