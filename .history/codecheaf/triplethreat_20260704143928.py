'''Triple Threat
For a binary string 
A
A of length 
3
N
3N, we define a new binary string 
f
(
A
)
f(A) of length 
N
N via the following rule:

For each index 
i
i (
1
≤
i
≤
N
1≤i≤N), the 
i
i-th character of 
f
(
A
)
f(A) is the most frequent element among the three values 
(
A
i
,
A
i
+
N
,
A
i
+
2
N
)
(A 
i
​
 ,A 
i+N
​
 ,A 
i+2N
​
 ).
For example, if 
N
=
3
N=3 and 
A
=
010100110
A=010100110 then 
f
(
A
)
=
110
f(A)=110 because:

The first character is the most frequent element among 
(
A
1
,
A
4
,
A
7
)
=
(
0
,
1
,
1
)
(A 
1
​
 ,A 
4
​
 ,A 
7
​
 )=(0,1,1), which is 
1
1.
The second character is the most frequent element among 
(
A
2
,
A
5
,
A
8
}
=
(
1
,
0
,
1
)
(A 
2
​
 ,A 
5
​
 ,A 
8
​
 }=(1,0,1), which is 
1
1.
The third character is the most frequent element among 
(
A
3
,
A
6
,
A
9
)
=
(
0
,
0
,
0
)
(A 
3
​
 ,A 
6
​
 ,A 
9
​
 )=(0,0,0), which is 
0
0.
You're given two integers 
N
N and 
X
X. Find any binary string 
A
A of length 
3
N
3N satisfying the following conditions:

A
A contains exactly 
X
X ones and 
3
N
−
X
3N−X zeros, and
f
(
A
)
f(A) is lexicographically minimum
†
†
  across all strings satisfying the first condition.
If there are multiple valid strings, you may find any of them.
Note that you do not need to lexicographically minimize 
A
A, but rather find 
A
A that minimizes 
f
(
A
)
f(A) lexicographically.

†
†
 We say a binary string 
P
P is lexicographically smaller than a binary string 
Q
Q of the same length if and only if there exists an index 
i
i such that:

P
j
=
Q
j
P 
j
​
 =Q 
j
​
  for each 
1
≤
j
<
i
1≤j<i, and
P
i
=
0
P 
i
​
 =0 but 
Q
i
=
1
Q 
i
​
 =1
Input Format
The first line of input will contain a single integer 
T
T, denoting the number of test cases.
Each test case consists of a single line of input, containing 
2
2 space-separated integers 
N
N and 
X
X.
Output Format
For each test case, output on a new line the binary string 
A
A of length 
3
N
3N you found that contains exactly 
X
X ones and lexicographically minimizes 
f
(
A
)
f(A).

If there are multiple valid solutions, any of them will be accepted.

Constraints
1
≤
T
≤
15250
1≤T≤15250
1
≤
N
≤
100
1≤N≤100
0
≤
X
≤
3
N
0≤X≤3N
Sample 1:
Input
Output
3
1 0
2 2
3 5
000
100001
011101001
Explanation:
Test case 
1
1: We need a string of length 
3
3 with 
0
0 ones. The only choice is 
000
000 so that's the answer.

Test case 
2
2: We need a string of length 
6
6 with 
2
2 ones. For 
A
=
100001
A=100001 we have 
f
(
A
)
=
00
f(A)=00 which is clearly lexicographically minimum.
So, this 
A
A is a valid answer.

Test case 
3
3: We need a string of length 
9
9 with 
5
5 ones. For 
A
=
011101001
A=011101001 we have 
f
(
A
)
=
001
f(A)=001. It can be proved that we cannot obtain a lexicogaphically smaller value of 
f
(
A
)
f(A) under the given constraints.'''

t = int(input())

for _ in range(t):
    n, ones = map(int, input().split())

    zeroCols = min(n, (3 * n - ones) // 2)
    mat = [[0] * 3 for _ in range(n)]

    for row in range(zeroCols):
        if ones:
            mat[row][0] = 1
            ones -= 1

    for row in range(zeroCols, n):
        mat[row][0] = 1
        mat[row][1] = 1
        ones -= 2

    for row in range(zeroCols, n):
        if ones:
            mat[row][2] = 1
            ones -= 1

    print("".join(str(mat[row][col]) for col in range(3) for row in range(n)))
    