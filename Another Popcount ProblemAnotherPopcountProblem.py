#Hacks are disabled in this problem.

#ou are given two integers n and k.

#Your task is to construct a sequence a consisting of k non-negative integers a1,a2,…,ak
 #such that:

#∑ki=1ai≤n
#The total number of set bits, i.e., ∑ki=1popcount(ai), is as large as possible.You only need to output the maximum possible value of ∑ki=1popcount(ai).

#Here, popcount(x) denotes the number of 1bits in the binary representation of x
 #For example, 
 #popcount(6)=popcount((110)2)=2
#, and popcount(0)=0
#.


#Input
#Each test contains multiple test cases. The first line contains the number of test cases t (1≤t≤103). The description of the test cases follows.

#Each of the next  lines contains two integers n and k (1≤n,k≤106) — the maximum allowed sum of the sequence and the length of the sequence, respectively.

#Output For each test case, output a single integer — the maximum possible value of ∑ki=1popcount(ai).

#Example
#InputCopy
#6
#2 1
#3 1
#6 2
#14142 137205
#000000 100
#1000000 1000000
#OutputCopy
#1
#2
#4
#14142
#1322
#1000000


t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    ans = 0
    cost = 1
    rem = n

    while rem >= cost:
        take = min(k, rem // cost)
        ans += take
        rem -= take * cost
        cost *= 2

    print(ans)