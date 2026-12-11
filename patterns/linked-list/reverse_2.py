def reverse_between(head, m, n, ListNode):
    dummy = ListNode(0, next=head)
    prev = dummy

    # find reversed start
    for _ in range(m - 1):
        prev = prev.next

    curr = prev.next  # curr is the start point
    for _ in range(n - m):
        next_node = curr.next
        curr.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node

    return dummy.next
