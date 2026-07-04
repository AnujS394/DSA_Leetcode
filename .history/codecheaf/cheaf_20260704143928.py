'''Favorite Words
Chef loves his own name. So, he likes a word if and only if it either starts with the letter 'c', or ends with the letter 'f' (or both).

You are given a string 
S
S that represents a four-letter word.
S
S contains only lowercase English letters.

Does Chef like the word represented by string 
S
S?

Input Format
The only line of input will contain a string 
S
S, consisting of four lowercase English letters.
Output Format
Output a single string denoting the answer: Yes if Chef likes the given word, and No otherwise.

Each letter of the output may be printed in either uppercase or lowercase, i.e. the strings NO, No, nO, and no will be treated as equivalent.

Constraints
S
S has length 
4
4
Each character of 
S
S is one among 
{
a
,
b
,
…
,
z
}
{a,b,…,z}.
Sample 1:
Input
Output
chef
Yes
Explanation:
"chef" starts with c and ends with f, so Chef likes the word.

Sample 2:
Input
Output
claw
Yes
Explanation:
"claw" starts with c, so Chef likes the word.

Sample 3:
Input
Output
ofcy
No
Explanation:
"ofcy" neither starts with c nor ends with f, so Chef doesn't like the word.

Sample 4:
Input
Output
hoof
Yes
Explanation:
"hoof" ends with f, so Chef likes the word.'''

s = input().strip()
if s[0] == 'c' or s[-1] == 'f':
    print("Yes")
else:
    print("No")