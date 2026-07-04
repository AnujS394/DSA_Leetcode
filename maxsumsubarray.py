class Solution:
    def maxSubarraySum(self, arr, k):
        n = len(arr)
        if n < k:
            return 0

        current_sum = sum(arr[:k])
        max_sum = current_sum

        for i in range(1, n - k + 1):
            current_sum = current_sum - arr[i - 1] + arr[i + k - 1]
            max_sum = max(max_sum, current_sum)

        return max_sum