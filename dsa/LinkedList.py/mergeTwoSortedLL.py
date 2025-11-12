

def merge_sorted_lists(l1, l2):
    if not l1:
        return l2
    if not l2:
        return l1

    if l1.data < l2.data:
        l1.next = merge_sorted_lists(l1.next, l2)
        return l1
    else:
        l2.next = merge_sorted_lists(l1, l2.next)
        return l2
# Example usage:
if __name__ == "__main__":  
    from basics import LinkedList

    ll1 = LinkedList()
    ll1.insert_end(1)
    ll1.insert_end(3)
    ll1.insert_end(5)

    ll2 = LinkedList()
    ll2.insert_end(2)
    ll2.insert_end(4)
    ll2.insert_end(6)

    print("First Sorted Linked List:")
    ll1.print_list()  # Output: 1 -> 3 -> 5 -> None

    print("Second Sorted Linked List:")
    ll2.print_list()  # Output: 2 -> 4 -> 6 -> None

    merged_head = merge_sorted_lists(ll1.head, ll2.head)
    merged_ll = LinkedList()
    merged_ll.head = merged_head

    print("Merged Sorted Linked List:")
    merged_ll.print_list()  # Output: 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> None
    