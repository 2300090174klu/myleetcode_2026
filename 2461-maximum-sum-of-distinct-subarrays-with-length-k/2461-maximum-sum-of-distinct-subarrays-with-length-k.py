from typing import List
class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        res = 0
        pre_idx = {}
        cur_sum = 0
        l = 0
        for r in range(len(nums)):
            cur_sum += nums[r]
            i = pre_idx.get(nums[r], -1)
            while l <= i or r - l + 1 > k:
                cur_sum -= nums[l]
                l += 1
            if r - l + 1 == k:
                res = max(res, cur_sum)
            pre_idx[nums[r]] = r
        return res        