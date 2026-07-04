class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        largest_product = []
        for i in range(n):
            product = 1

            for j in range(i,n):
                product *= nums[j]
                largest_product.append(product)
        return max(largest_product)

        