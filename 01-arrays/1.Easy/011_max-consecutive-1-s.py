# Max consecutive 1's — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/max-consecutive-1-s/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # TODO: return the length of the longest contiguous run of 1s.
        count = best= 0
        for num in nums:
            count = count + 1 if num ==1 else 0
            best = max(best,count)
        return best
        
        
# Passed test cases:
# 1. Input: {"nums": [1, 1, 0, 1, 1, 1]} => Expected: 3
# 2. Input: {"nums": [1, 0, 1, 1, 0, 1]} => Expected: 2
# 3. Input: {"nums": [0, 0]} => Expected: 0
