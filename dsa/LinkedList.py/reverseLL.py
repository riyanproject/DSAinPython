def reverse_linked_list(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next= prev
        prev = current
        current = next_node
    return prev
# Example usage:
if __name__ == "__main__":  
    from basics import LinkedList

    ll = LinkedList()
    ll.insert_end(1)
    ll.insert_end(2)
    ll.insert_end(3)
    print("Original Linked List:")
    ll.print_list()  # Output: 1 -> 2 -> 3 -> None

    ll.head = reverse_linked_list(ll.head)
    print("Reversed Linked List:")
    ll.print_list()  # Output: 3 -> 2 -> 1 -> None