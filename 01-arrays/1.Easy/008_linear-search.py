# Linear search — 01-arrays
# For full question visit: https://diffpush.pages.dev/p/linear-search/
# Solved via DiffPush — pushed from the workspace on green.
class Solution:
    def search(self, arr: list[int], n: int, k: int) -> int:
        # TODO: return the first index holding k, or -1 when k is absent.
        for i in range(len(arr)):
            if k==arr[i]:
                return i
        return -1
# Passed test cases:
# 1. Input: {"arr": [9, 7, 2, 16, 4, 18], "k": 16, "n": 6} => Expected: 3
# 2. Input: {"arr": [1, 2, 3, 4, 5], "k": 5, "n": 5} => Expected: 4
# 3. Input: {"arr": [-3, 0, 5, 9], "k": 7, "n": 4} => Expected: -1
