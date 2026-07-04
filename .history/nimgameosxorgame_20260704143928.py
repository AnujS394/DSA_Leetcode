#Hacks are disabled in this problem.

#Alice and Bob are playing a game with an array a consisting of n non-negative integers. Alice goes first.

#In each turn, the current player must choose an array of n non-negative integers b=[b1,b2,…,bn] that satisfies the following conditions:

#1.0≤bi≤ai for all 1≤i≤n;
#2.∑ni=1bi>0 (i.e. the array b does not consist entirely of zeros);
#3.b1⊕b2⊕…⊕bn=0, where ⊕ denotes the bitwise XOR operation.
#After choosing the array b, the player updates the array a by performing ai←ai−bi for all 1≤i≤n.

#The player who cannot perform such an operation loses the game.

#Determine the number of valid choices for the array b that Alice can make on her first turn to guarantee a win, assuming both players play optimally. Since this number may be large, output the answer modulo 998244353.

#Input
E#ach test contains multiple test cases. The first line contains the number of test cases t (1≤t≤104). The description of the test cases follows.

#The first line of each test case contains a single integer n (1≤n≤106) — the length of the array .

#The second line of each test case contains n integers a1,a2,…,an (1≤ai<230) — the contents of the array a

#It is guaranteed that the sum of n over all test cases does not exceed 106.

#Output
#For each test case, output the number of valid choices for the array b that Alice can make on her first turn to guarantee a win modulo 998244353.

#Example
#InputCopy
#5 (in 2)
#1
#1
#2
#1 2
#5
#1 4 5 2 6
#1
#1073741823
#3
#1 2 3
#OutputCopy
#0
#1
#3
#0
#1

MOD = 998244353

def solve():
    n = int(input())
    a = list(map(int, input().split()))
    
    if n == 1:
        print(0)
        return
    
    X = 0
    for x in a:
        X ^= x
    
    count = 0
    
    if X == 0:
        count += 1
    
    for ak in a:
        if (X ^ ak) < ak:
            count += 1
    
    print(count % MOD)

t = int(input())
for _ in range(t):
    solve()