class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l, r = 0, 0
        cursum = 0
        minlen = float("inf")

        while r < len(nums):
            cursum += nums[r]

            while cursum >= target:
                minlen = min(minlen, r - l + 1)
                cursum -= nums[l]
                l += 1

            r += 1

        return 0 if minlen == float("inf") else minlen