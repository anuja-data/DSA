class Node:
    def __init__(self, data):
        self.data = data          # store node value
        self.left = None          # left child  (smaller values)
        self.right = None         # right child (bigger values)


# Binary search tree
class BST:
    def __init__(self):
        self.root = None          # initially tree is empty

    # 1. Insert operation
    def insert(self, root, data):
        if root is None:                          # empty place found
            return Node(data)                     # create the new node here
        if data < root.data:                      # smaller -> go left
            root.left = self.insert(root.left, data)
        if data > root.data:                      # bigger -> go right
            root.right = self.insert(root.right, data)
        return root

    # 2. Search a node
    def search(self, root, key):
        if root is None:                          # reached the end -> not found
            return False
        if root.data == key:                      # found
            return True
        if key < root.data:                       # smaller -> search in left side
            return self.search(root.left, key)
        return self.search(root.right, key)       # bigger -> search in right side

    # 3. Inorder traversal  (left, root, right)
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 4. Preorder traversal  (root, left, right)
    def preorder(self, root):
        if root is not None:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # 5. Postorder traversal  (left, right, root)
    def postorder(self, root):
        if root is not None:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # 6. Level order traversal  (level by level, uses a queue)
    def level_order(self, root):
        if root is None:
            return
        queue = [root]                            # start with the root
        while len(queue) > 0:
            node = queue.pop(0)                   # take the first node from the queue
            print(node.data, end=" ")
            if node.left is not None:             # add children at the back
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

    # 7. Find min  (keep going left)
    def find_min(self, root):
        if root is None:
            return None
        while root.left is not None:
            root = root.left
        return root.data                          # return min value

    # 8. Find max  (keep going right)
    def find_max(self, root):
        if root is None:
            return None
        while root.right is not None:
            root = root.right
        return root.data                          # return max value

    # 9. Height of BST  (counted in nodes, empty tree = 0)
    def height(self, root):
        if root is None:
            return 0
        left_height = self.height(root.left)
        right_height = self.height(root.right)
        return 1 + max(left_height, right_height) # 1 + taller side

    # 10. Count total nodes
    def count_nodes(self, root):
        if root is None:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)

    # 11. Count leaf nodes  (nodes with no child)
    def count_leaf_nodes(self, root):
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        return self.count_leaf_nodes(root.left) + self.count_leaf_nodes(root.right)

    # 12. Find level of a node  (root is level 1, returns 0 if not found)
    def level_of_node(self, root, key, level):
        if root is None:
            return 0
        if root.data == key:
            return level
        if key < root.data:
            return self.level_of_node(root.left, key, level + 1)
        return self.level_of_node(root.right, key, level + 1)

    # 13. Maximum depth  (longest path from root to a leaf)
    def max_depth(self, root):
        if root is None:
            return 0
        return 1 + max(self.max_depth(root.left), self.max_depth(root.right))

    # 14. Minimum depth  (shortest path from root to the nearest leaf)
    def min_depth(self, root):
        if root is None:
            return 0
        if root.left is None:                     # only right child -> go right
            return 1 + self.min_depth(root.right)
        if root.right is None:                    # only left child -> go left
            return 1 + self.min_depth(root.left)
        return 1 + min(self.min_depth(root.left), self.min_depth(root.right))

    # 15. Show a node with its left and right child
    def show_children(self, root, key):
        while root is not None and root.data != key:     # find the node
            if key < root.data:
                root = root.left
            else:
                root = root.right
        if root is None:
            print("Node not found")
            return
        print("Node:", root.data)
        if root.left is not None:
            print("Left child :", root.left.data)
        else:
            print("Left child : None")
        if root.right is not None:
            print("Right child:", root.right.data)
        else:
            print("Right child: None")

    # 16. Delete a node
    def delete(self, root, key):
        if root is None:                          # key not found
            return None
        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:                                     # this is the node to delete
            # Case 1: leaf node (no child) -> just remove it
            if root.left is None and root.right is None:
                return None
            # Case 2: one child -> the child takes its place
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            # Case 3: two children -> use inorder successor
            #         (smallest value of the right side)
            successor = root.right
            while successor.left is not None:
                successor = successor.left
            root.data = successor.data            # copy successor value here
            root.right = self.delete(root.right, successor.data)   # delete the successor
        return root


# ------------- main program -------------
bst = BST()                                       # creates BST obj

values = [50, 30, 70, 20, 40, 60, 80]
# insert all elements one by one
for value in values:
    bst.root = bst.insert(bst.root, value)

print("Inorder")
bst.inorder(bst.root)
print()                                           # move to the next line

print("Preorder")
bst.preorder(bst.root)
print()

print("Postorder")
bst.postorder(bst.root)
print()

print("Level order")
bst.level_order(bst.root)
print()

print("Search 60:", bst.search(bst.root, 60))
print("Search 99:", bst.search(bst.root, 99))

print("min value", bst.find_min(bst.root))
print("max value", bst.find_max(bst.root))

print("Height", bst.height(bst.root))
print("Total nodes", bst.count_nodes(bst.root))
print("Leaf nodes", bst.count_leaf_nodes(bst.root))
print("Level of 40:", bst.level_of_node(bst.root, 40, 1))
print("Max depth", bst.max_depth(bst.root), "| Min depth", bst.min_depth(bst.root))

bst.show_children(bst.root, 30)

print("Delete leaf node 20")
bst.root = bst.delete(bst.root, 20)
bst.inorder(bst.root)
print()

print("Delete node with one child 30")
bst.root = bst.delete(bst.root, 30)
bst.inorder(bst.root)
print()

print("Delete node with two children 50")
bst.root = bst.delete(bst.root, 50)
bst.inorder(bst.root)
print()
print("New root:", bst.root.data)
