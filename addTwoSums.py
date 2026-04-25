class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            #thêm số mới
            total = v1 + v2 + carry
            #trường hợp 7 + 8 = 15
            carry = total // 10

            #cập nhất node mới
            current.next = ListNode(total % 10)
            #nhảy qua node mới
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next
    
def create_list(arr):
    dummy = ListNode(0)
    current = dummy
    for num in arr:
        current.next = ListNode(num)
        current = current.next
    return dummy.next

def print_list(node):
    while node:
        print(node.val, end=" -> ")
        node = node.next
    print("None")

l1 = create_list([5, 9, 9])
l2 = create_list([5, 9, 9])

sol = Solution()
result = sol.addTwoNumbers(l1, l2)

print_list(result)