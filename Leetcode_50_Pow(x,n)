"""LeetCode 50. Pow(x, n)
https://leetcode.com/problems/powx-n/

Return x raised to the integer power n. n may be negative or zero and fits in a
32-bit signed integer. Do not use ** or pow().

Work one stage at a time, in order. Unimplemented stages raise
NotImplementedError and their tests are skipped.
Run: python3 -m unittest discover -s tests -p "test_p0050*" -v
"""

# Your notes — fill these in, in your own words, before coding each stage.
# State:
# Recurrence:
# Base cases:
# Recursion tree / overlapping subproblems:
# Complexity (time / space) per stage:


def my_pow_recursive(x: float, n: int) -> float:
    """Stage 3: your first plain recursive solution (tested only for |n| <= 500)."""
    # 
    if n==0: return 1
    elif n<0:
        return (1/x)*my_pow_recursive(1/x, -n-1)
    else: return x*my_pow_recursive(x, n-1)


def my_pow_optimized(x: float, n: int) -> float:
    """Stage 9: a version fast enough for n = -2**31 or 2**31 - 1."""
    if n==0: return 1
    elif n<0:
        half=my_pow_optimized(1/x, -n//2)
        return half*half* my_pow_recursive(1/x, n-2*(n//2))
    else: 
        half=my_pow_optimized(x, n//2)
        return half*half*my_pow_recursive(x, n-2*(n//2))
        
    # raise NotImplementedError
