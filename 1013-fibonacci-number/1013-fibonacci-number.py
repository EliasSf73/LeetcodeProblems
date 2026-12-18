class Solution(object):
     
          # we need a cache to store results ( sequences at given index n)
     def fib_recursive(n: int) -> int:
          
           """Stage 3: plain recursion, no caching."""
          if n==1 or n==0: return n
          else:
              return fib_recursive(n-1)+ fib_recursive(n-2)
         # raise NotImplementedError
          
        


     def fib_memo(n: int) -> int:
         """Stage 7: top-down recursion with memoization."""
         memo_cache={}# shared cache for all helper calls
         def helper(m):
             # return if we have already computed it
             if m in memo_cache: return memo_cache[m]
             # if not, typical recursion
             if m<=1: return m # for 0 and 1
             else:
                 memo_cache[m]= helper(m-1) + helper(m-2)
             result=memo_cache[m]
             return result
         
         return helper(n)
         # raise NotImplementedError


     def fib_tabulation(n: int) -> int:
         """Stage 8: bottom-up tabulation."""
         results=[0,1]
         for i in  range(2,n+1):
             results.append(results[i-1]+ results[i-2])
         return results[n]
     
     
     def fib_space_optimized(n: int) -> int:
         """Stage 9: bottom-up with reduced memory."""
         if n<=1: return n
         left,right=0,1
         for i in range(n-2):
             pre_left=left
             left=right
             right=pre_left + right
         return left+right

    
