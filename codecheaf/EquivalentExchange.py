'''Equivalent Exchange
A certain shop sells two colors of stones: red stones and blue stones.

Today, 
N
N customers, numbered 
1
,
2
,
…
,
N
1,2,…,N, will visit the shop in order.
The 
i
i-th customer will request a trade with parameter 
A
i
A 
i
​
 , where:

If 
A
i
>
0
A 
i
​
 >0, then the 
i
i-th customer will give 
A
i
A 
i
​
  red stones to the shop, and wants 
A
i
A 
i
​
  blue stones in return.
If 
A
i
<
0
A 
i
​
 <0, then the 
i
i-th customer will give 
−
A
i
−A 
i
​
  blue stones to the shop, and wants 
−
A
i
−A 
i
​
  red stones in return.
It is guaranteed that 
A
i
≠
0
A 
i
​
 =0 for all 
1
≤
i
≤
N
1≤i≤N.

The shop can only hold a total of 
K
K stones.
At the start of the day, before any customers enter, the shopkeeper will choose an integer 
X
X (
0
≤
X
≤
K
0≤X≤K), and stock the shop with 
X
X red stones and 
K
−
X
K−X blue stones.

Determine if it is possible for the shopkeeper process all 
N
N trades without ever running out of stones of either color.
More formally, determine if it is possible to choose 
X
X in such a way that the following condition holds:

The number of red stones and the number of blue stones in the shop both remain non-negative at all points of time.
Input Format
The first line of input will contain a single integer 
T
T, denoting the number of test cases.
Each test case consists of two lines of input.
The first line of each test case contains two space-separated integers 
N
N and 
K
K — the number of trades and the total number of stones in the shop.
The second line contains 
N
N space-separated integers 
A
1
,
…
,
A
N
A 
1
​
 ,…,A 
N
​
 .
Output Format
For each test case, output on a new line the answer: Yes if it's possible to always have a non-negative number of both colors of stones, and No otherwise.

Each letter of the output may be printed in either uppercase or lowercase, i.e. the strings NO, No, nO, and no will be treated as equivalent.

Constraints
1
≤
T
≤
100
1≤T≤100
1
≤
N
≤
100
1≤N≤100
1
≤
K
≤
1000
1≤K≤1000
−
100
≤
A
i
≤
100
−100≤A 
i
​
 ≤100
A
i
≠
0
A 
i
​
 =0
Sample 1:
Input
Output
4
3 10
5 2 -9
2 3
2 2
4 12
-4 -7 8 -10
4 8
8 -8 8 -8
Yes
No
No
Yes
Explanation:
Test case 
1
1: One possibility is for the shopkeeper to choose 
X
=
2
X=2, starting with 
2
2 red stones and 
8
8 blue stones. Then,

A
1
=
5
A 
1
​
 =5, so the first customer will give 
5
5 red stones and wants 
5
5 blue stones.
After this transaction, the shop has 
7
7 red stones and 
3
3 blue stones.
A
2
=
2
A 
2
​
 =2, so the second customer will give 
2
2 red stones and wants 
2
2 blue stones.
After this transaction, the shop has 
9
9 red stones and 
1
1 blue stone.
A
3
=
−
9
A 
3
​
 =−9, so the third customer will give 
9
9 blue stones and wants 
9
9 red stones.
After this transaction, the shop has 
0
0 red stones and 
10
10 blue stones.
The number of stones of both types were always 
≥
0
≥0, so this is a success and the answer is Yes.

Test case 
2
2: We have 
K
=
3
K=3. Note that:

If 
X
=
2
X=2 or 
X
=
3
X=3 is chosen, then we start with 
≤
1
≤1 blue stone.
However, the first transaction asks for 
2
2 blue stones so we'll end up negative. Thus, these are not valid.
If 
X
=
0
X=0 or 
X
=
1
X=1 are chosen, after the first transaction we give away two blue stones; so we again have 
≤
1
≤1 blue stone remaining.
The second transaction also asks for 
2
2 blue stones and we're thus unable to complete it.
Since no starting value of 
X
X is valid, the answer is No.

Test case 
3
3: It can be verified that no matter the choice of 
X
X in 
[
0
,
12
]
[0,12] will allow us to keep a non-negative number of red and blue stones at all times; so the answer is No.

Test case 
4
4: We can choose 
X
=
0
X=0 and then all transactions are valid.'''

# cook your dish here
for _ in range(int(input())):
    n, k = map(int, input().split())
    total = low = 0
    high = k

    for num in map(int, input().split()):
        total += num
        low = max(low, -total)
        high = min(high, k - total)

    print("Yes" if low <= high else "No")