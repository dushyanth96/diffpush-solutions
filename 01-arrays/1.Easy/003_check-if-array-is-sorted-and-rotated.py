# Check if array is sorted and rotated — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/check-if-array-is-sorted-and-rotated/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def check(self, nums: list[int]) -> bool:
        # TODO: return True if nums is a rotation of a non-decreasing array.
        n=len(nums)
        if n<=1:
          return True
        count =0
        for i in range(n):
            if nums[i]>nums[(i+1)%n]:
              count +=1
        if count<=1:
            return True
        else:
            return False
            
        
        
# Passed test cases:
# 1. Input: {"nums": [3, 4, 5, 1, 2]} => Expected: true
# 2. Input: {"nums": [2, 1, 3, 4]} => Expected: false
# 3. Input: {"nums": [1, 1, 1]} => Expected: true
