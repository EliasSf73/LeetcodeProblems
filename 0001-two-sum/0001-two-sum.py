class Solution:
    
    #1. dictionary based

    def two_sum_indices(nums: list[int], target: int) -> tuple[int, int]:
        """Return two distinct zero-based indices in either order.
    
        Exactly one pair of indices is valid. Values may repeat.
        """
        # store.items()
        # raise NotImplementedError
        store= dict()
        for i in range(len(nums)):
            current=nums[i]
            candidate=target-nums[i]
            if candidate not in store:
               store[current]=i
            else: return (store[candidate],i)


    #2. hash based
    def two_sum_indices(nums: list[int], target: int) -> tuple[int, int]:
        """Return two distinct zero-based indices in either order.
    
        Exactly one pair of indices is valid. Values may repeat.
        """
        visited=set()
        for i in range(len(nums)):
            current=nums[i]
            if target-current not in visited:
                visited.add(current)
            else:
                return [nums.index(target-current),i]

    

