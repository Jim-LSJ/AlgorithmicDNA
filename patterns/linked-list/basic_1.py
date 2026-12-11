def traverse(head):
    node = head
    while node:
        node = node.next


def delete_node(head, val, ListNode):
    dummy = ListNode(0, next=head)
    node = head
    prev = dummy
    while node:
        if node.val == val:
            prev.next = node.next
            node = node.next
        else:
            prev, node = prev.next, node.next

    return dummy.next
