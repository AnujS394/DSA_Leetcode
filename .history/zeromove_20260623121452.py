class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        arr=(0,1,0,12,13)
j=0
for i in range (len(arr)):
    if arr[i]!=0:
        arr[i],arr[j]=arr[j],arr[i]
        j+=1