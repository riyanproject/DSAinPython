"""A Tree is a non-linear data structure made of nodes connected by edges.
	•	The top node is called the root.
	•	Each node may have children.
	•	Nodes with no children are leaves.
A Binary Search Tree (BST) is a special type of binary tree that maintains sorted order:
    •	For each node, all values in the left subtree are less than the node's value.
    •	All values in the right subtree are greater than the node's value.
This property allows for efficient searching, insertion, and deletion operations."""

class Node:
    def __init__(self,data): #constructor
        self.data = data 
        self.left = None
        self.right = None
#1️⃣ Inorder (Left → Root → Right)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=' ')
        inorder(root.right)

#2️⃣ Preorder (Root → Left → Right)
def preorder(root):
    if root:
        print(root.data, end=' ')
        preorder(root.left)
        preorder(root.right)

#3️⃣ Postorder (Left → Right → Root)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=' ')