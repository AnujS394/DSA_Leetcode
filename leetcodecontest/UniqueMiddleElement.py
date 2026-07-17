'''Q1. Unique Middle Element
Easy
3 pt.
You are given an integer array nums of odd length n.

Return true if the middle element of nums appears exactly once in the array. Otherwise return false.

 

Example 1:

Input: nums = [1,2,3]

Output: true

Explanation:

The middle element of nums is 2, which appears exactly once.

Thus, the answer is true.

Example 2:

Input: nums = [1,2,2]

Output: false

Explanation:

The middle element of nums is 2, which appears twice.

Thus, the answer is false.

 ©leetcode'''
class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        middle_index = len(nums) // 2
        middle_elem = nums[middle_index]
        count = nums.count(middle_elem)
        return count == 1
    