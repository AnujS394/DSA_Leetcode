class Solution:
    def maxSum(self, nums: list[int], k: int, mul: int) -> int:
        nums.sort(reverse=True)
        ans = 0
        for i in range(len(nums)):
            ans += max(nums[i], nums[i] * (mul - i))
        return ans
    