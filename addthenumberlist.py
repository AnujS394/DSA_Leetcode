'''You are given the head of two singly linked lists head1 and head2 representing two non-negative integers. You need to return the head of the linked list representing the sum of these two numbers.

Note: There can be leading zeros in the input lists, but there should not be any leading zeros in the output list.

Examples:

Input: 
    
Output:  1 -> 1 -> 2 -> 2
Explanation: Given numbers are 123 and 999. There sum is 1122.
    
Input: 
    
Output: 7 -> 0 
Explanation: Given numbers are 63 and 7. There sum is 70.
    
Constraints:
1 ≤ Number of nodes in head1, head2 ≤ 105
0 ≤ node->data ≤ 9'''

'''
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
'''

class Solution:
    def addTwoLists(self, head1, head2):
        arr1 = []
        arr2 = []

        while head1:
            arr1.append(head1.data)
            head1 = head1.next

        while head2:
            arr2.append(head2.data)
            head2 = head2.next

        arr1.reverse()
        arr2.reverse()

        carry = 0
        ans = []

        i = 0
        while i < len(arr1) or i < len(arr2) or carry:

            if i < len(arr1):
                x = arr1[i]
            else:
                x = 0

            if i < len(arr2):
                y = arr2[i]
            else:
                y = 0

            total = x + y + carry
            ans.append(total % 10)
            carry = total // 10

            i += 1

        ans.reverse()

        while len(ans) > 1 and ans[0] == 0:
            ans.pop(0)

        head = Node(ans[0])
        temp = head

        for i in range(1, len(ans)):
            temp.next = Node(ans[i])
            temp = temp.next

        return head