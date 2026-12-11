def merge(head1, head2, ListNode):
    dummy = ListNode()
    node = dummy
    while head1 and head2:
        if head1.val < head2.val:
            node.next = head1
            head1 = head1.next
        else:
            node.next = head2
            head2 = head2.next
        node = node.next

    node.next = head1 if head1 else head2
    return dummy.next
