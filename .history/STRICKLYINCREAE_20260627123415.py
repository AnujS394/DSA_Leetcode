#You have n stacks of blocks. The i-th stack contains hi blocks and it's height is the number of blocks in it. In one move you can take a block from the i-th stack (if there is at least one block) and put it to the i+1-th stack. Can you make the sequence of heights strictly increasing?

#Note that the number of stacks always remains n: stacks don't disappear when they have 0blocks.

#Input First line contains a single integer t(1≤t≤104) — the number of test cases.

#The first line of each test case contains a single integer n(1≤n≤100). The second line of each test case contains nintegers hi(0≤hi≤109)— starting heights of the stacks.

#It's guaranteed that the sum of all n does not exceed 104.

#Output
#For each test case output YES if you can make the sequence of heights strictly increasing and NO otherwise.

#You may print each letter in any case (for example, YES, Yes, yes, yEs will all be recognized as positive answer).

#Example
#InputCopy
# 6
#2
#1 2
#2
#1 0
#3
#4 4 4
#2
#0 0
#3
#0 1 0
#4
#1000000000 1000000000 1000000000 1000000000
##OutputCopy
#YES
#YeS
#YES
#NO
#NO
#YES



t = int(input())
for i in range(t):
    n = int(input())
    arr = list(map(int, input().split())) 

    for i in range(n-1):
        if arr[i] == arr[i+1]:
            arr[i+1] += 1
        elif arr[i] > arr[i+1]:
            arr[i+1] += arr[i] - arr[i+1] + 1
        elif arr[i] < arr[i+1]:
            pass
    if arr == sorted(arr) and len(arr) == len(set(arr)):
        print("YES")
    else:
        print("NO")








t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    for i in range(n-1):
        if arr[i] == arr[i+1]:
            arr[i+1] += 1
        elif arr[i] > arr[i+1]:
            arr[i+1] += arr[i] - arr[i+1] + 1
        elif arr[i] < arr[i+1]:
            pass

    if arr == sorted(arr) and len(arr) == len(set(arr)):
        print("YES")
    else:
        print("NO")