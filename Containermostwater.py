#You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

#Find two lines that together with the x-axis form a container, such that the container contains the most water.

#Return the maximum amount of water a container can store.

#Notice that you may not slant the containe

class Solution:
    def maxArea(self, height: List[int]) -> int:
        n = len(height)
        left=0
        right=n-1
        max_water = 0
        for i in range(n):
            h = min(height[left] , height[right])
            distance = right-left
            contain = h * distance
            max_water=max(contain,max_water)
            if height[left]<height[right]:
                   left +=1
            else:
                right -= 1
                
        return max_water