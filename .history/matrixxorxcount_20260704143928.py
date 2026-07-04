#Milkcat2009 has a matrix a with n rows and m columns consisting of integers 0 and 1. The rows are numbered from 1 to n, and the columns are numbered from 1 to m. The element in the i-th row and j-th column is denoted as ai,j.

#Milkcat2009's AI scans every single submatrix∗ of a consisting of r rows and c columns. The AI considers the matrix clean if the bitwise XOR sum of elements in each such submatrix is equal to 0.Formally, the matrix a is valid if and only if for all 1≤i≤n−r+1 and 1≤j≤m−c+1:⨁x=ii+r−1⨁y=jj+c−1ax,y=0

#where ⊕ denotes summation with the bitwise XOR operation.
#Your task is, given various sets of integers n,m,r,c, to count the number of clean matrices of n rows and m columns with respect to scanning dimensions r and c. Since the answer can be very large, calculate it modulo 998244353.


#A submatrix of a matrix is obtained by removing some rows (from the beginning and/or end) and/or columns (from the beginning and/or end) from the original matrix.

#Input
#Each test contains multiple test cases. The first line contains the number of test cases t (1≤t≤104). The description of the test cases follows.

#Each test case consists of a single line containing four integers n,m,r,c (1≤r≤n≤109, 1≤c≤m≤109), representing the dimensions of the matrix and the dimensions of the scanning area, respectively.

#OutputFor each test case, output a single integer representing the answer modulo 99824435.

#Example
#InputCopy
#8
#1 1 1 1
#2 3 1 2
#2 5 2 2
#3 5 2 2
#4 6 2 2
#100 14 52 6
#1000000000 1000000000 1000000000 1000000000
#1000000000 1000000000 1 1
#OutputCopy
#1
#4
#64
#128
#512
#543661425
#121099884
#1

mod = 998244353
t = int(input())

for i in range (t):
    n, m, r, c = map(int, input().split())
    ans = pow(2, (n - r + 1) * (m - c + 1), mod)
    print(ans)
    
    