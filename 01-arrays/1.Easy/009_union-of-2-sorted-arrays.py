# Union of 2 sorted arrays — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/union-of-2-sorted-arrays/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def findUnion(self, arr1: list[int], arr2: list[int], n: int, m: int) -> list[int]:
        # TODO: walk both sorted streams and emit every distinct value once.
        arr = sorted(list(set(arr1+arr2)))
        return arr
# Passed test cases:
# 1. Input: {"arr1": [1, 2, 3, 4, 5], "arr2": [1, 2, 3], "m": 3, "n": 5} => Expected: [1, 2, 3, 4, 5]
# 2. Input: {"arr1": [2, 2, 3, 4, 5], "arr2": [1, 1, 2, 3, 4], "m": 5, "n": 5} => Expected: [1, 2, 3, 4, 5]
# 3. Input: {"arr1": [-2, -2, 0], "arr2": [-2, 3, 3], "m": 3, "n": 3} => Expected: [-2, 0, 3]
