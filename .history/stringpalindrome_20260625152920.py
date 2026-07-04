#Given a string s, return true if the string is a palindrome. Otherwise, return false.

#A string is considered a palindrome if it reads the same forwards and backwards.

class Solution:
    def isPalindrome(self, s):
        return s == s[::-1]
        
