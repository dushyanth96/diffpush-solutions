# Rotate array left by 1place — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/rotate-array-left-by-1place/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def rotateLeftByOne(self, arr: list[int], n: int) -> list[int]:
        # TODO: shift every element one slot left and append the old head at the tail.
        # a = arr[0]
        for i in range(len(arr)-1):
            arr[i],arr[i+1]=arr[i+1],arr[i]
        return arr
# Passed test cases:
# 1. Input: {"ARR": [2, 3, 4, 5, 1], "n": 5} => Expected: [2, 3, 4, 5, 1]
# 2. Input: {"ARR": [0, 3, 9, -1], "n": 4} => Expected: [0, 3, 9, -1]
# 3. Input: {"ARR": [7], "n": 1} => Expected: [7]
