class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # 1. Insert a new node
    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        return root

    # 2. Search for a value
    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right, key)

    # 3. Find Minimum value node
    def find_min(self, root):
        current = root
        while current and current.left is not None:
            current = current.left
        return current

    # 4. Find Maximum value node
    def find_max(self, root):
        current = root
        while current and current.right is not None:
            current = current.right
        return current

    # 5. Delete a node
    def delete(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            # Case 1 & 2: Node has 0 or 1 child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            # Case 3: Node has 2 children (replace with inorder successor)
            temp = self.find_min(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)

        return root

    # 6. Traversals
    def inorder(self, root):    # Left -> Root -> Right (Sorted order)
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)

    def preorder(self, root):   # Root -> Left -> Right
        if root:
            print(root.key, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self, root):  # Left -> Right -> Root
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.key, end=" ")


bst = BST()
values = [150, 100, 200, 75, 125, 175, 250, 60, 90, 110]

for val in values:
    bst.root = bst.insert(bst.root, val)

print("Inorder (Ascending):", end=" ")
bst.inorder(bst.root)

print("\nPreorder:", end=" ")
bst.preorder(bst.root)

print("\nPostorder:", end=" ")
bst.postorder(bst.root)

# Search
found = bst.search(bst.root, 175)
print("\nSearch 175:", "Found" if found else "Not Found")

# Min & Max
print("Minimum:", bst.find_min(bst.root).key)
print("Maximum:", bst.find_max(bst.root).key)

# Delete
bst.root = bst.delete(bst.root, 100)
print("Inorder after deleting 100:", end=" ")
bst.inorder(bst.root)
