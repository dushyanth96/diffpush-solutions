# Move 0's to end — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/move-0-s-to-end/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # TODO: sweep every 0 to the tail in place, keeping real values in order.
        write=0
        for read in range(len(nums)):
            if nums[read]!=0:
                nums[write],nums[read]=nums[read],nums[write]
                write+=1
        return nums
# Passed test cases:
# 1. Input: {"nums": [1, 3, 12, 0, 0]} => Expected: [1, 3, 12, 0, 0]
# 2. Input: {"nums": [0]} => Expected: [0]
# 3. Input: {"nums": [0, 0, 0]} => Expected: [0, 0, 0]
