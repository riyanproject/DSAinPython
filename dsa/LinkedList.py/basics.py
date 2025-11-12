class Node:           #class and object
    def __init__(self, data):     #constructor
        self.data = data    #instance variable  
        self.next = None  #pointer to the next node

class LinkedList:  #linked list class
    def __init__(self):   #constructor
        self.head= None  #head pointer


    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:          # If the list is empty, make new_node the head
            self.head = new_node
            return
        temp = self.head      # Otherwise, temp is used to traverse to the end of the list
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete(self, key):
        temp = self.head

        if temp and temp.data == key:  # if head node itself holds the key to be deleted
            self.head = temp.next   
            temp = None     
            return 
        prev = None

        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return
        prev.next = temp.next   
        temp = None


    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def find_middle(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None
    
    #Detect Loop (Floyd’s Cycle Detection Algorithm)
    def detect_loop(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False

    

# Example usage:
if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_end(1)
    ll.insert_end(2)
    ll.insert_end(3)
    ll.print_list()  # Output: 1 -> 2 -> 3 -> None
    ll.delete(2)
    ll.print_list()  # Output: 1 -> 3 -> None
    print("Middle element is:", ll.find_middle())  # Output: Middle element is: 1
    print("Loop detected:" , ll.detect_loop())  # Output: Loop detected: False