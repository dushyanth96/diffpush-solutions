# Max consecutive 1's — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/max-consecutive-1-s/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # TODO: return the length of the longest contiguous run of 1s.
        count = 0
        max1s=[]
        for num in nums:
            if num ==1 :
                count+=1
            else:
                max1s.append(count)
                count =0
        max1s.append(count)
            
        return max(max1s)
        
# Passed test cases:
# 1. Input: {"nums": [1, 1, 0, 1, 1, 1]} => Expected: 3
# 2. Input: {"nums": [1, 0, 1, 1, 0, 1]} => Expected: 2
# 3. Input: {"nums": [0, 0]} => Expected: 0
