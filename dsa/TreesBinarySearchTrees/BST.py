"""A BST is a binary tree with an additional rule:

Left subtree has values < root
Right subtree has values > root
This property enables efficient search, insertion, and deletion operations."""

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    #insertion in BST
    def insert(root, key):
        if root is None:
            return Node(key)
        if key < root.data:
            root.left = Node.insert(root.left, key)
        else:
            root.right = Node.insert(root.right, key)
        return root
    
    #search in BST
    def search(root , key):
        if root == None or root.data == key:  
            return root
        if key < root.data:                         #easy just check left or right subtree
            return Node.search(root.left , key)
        return Node.search(root.right , key)
    
    def min_value_node(node):
        curr = node 
        while curr.left:
            curr = curr.left
        return curr
    
    def max_value_node(node):
        curr = node
        while curr.right:
            curr = curr.right
        return curr
    
    def hieght(node):
        if node is None:
            return 0
        return 1 + max(Node.height(node.left), Node.height(node.right))
    def inorder(root):
        if root:
            Node.inorder(root.left)
            print(root.data, end=' ')
            Node.inorder(root.right)

#usage example:
if __name__ == "__main__":  
    root = Node(15)
    Node.insert(root, 10)
    Node.insert(root, 20)
    Node.insert(root, 8)
    Node.insert(root, 12)
    Node.insert(root, 17)
    Node.insert(root, 25)

    print("Inorder Traversal of the BST:")
    inorder(root)  # Output: 8 10 12 15 17 20 25
    print()

    key_to_search = 12
    found_node = Node.search(root, key_to_search)
    if found_node:
        print(f"Node with key {key_to_search} found in the BST.")
    else:
        print(f"Node with key {key_to_search} not found in the BST.")

    min_node = Node.min_value_node(root)
    print(f"Minimum value in the BST: {min_node.data}")

    max_node = Node.max_value_node(root)
    print(f"Maximum value in the BST: {max_node.data}")

    height = Node.height(root)
    print(f"Height of the BST: {height}")
    
