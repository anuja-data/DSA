class Node:
    def __init__(self, pid, name):
        self.pid = pid
        self.name = name
        self.left = None
        self.right = None


def insert(root, pid, name):
    if root is None:
        return Node(pid, name)

    if pid < root.pid:
        root.left = insert(root.left, pid, name)
    else:
        root.right = insert(root.right, pid, name)

    return root


def display(root):
    if root:
        display(root.left)
        print("Patient ID:", root.pid, "Name:", root.name)
        display(root.right)


def search(root, pid):
    if root is None:
        return None

    if root.pid == pid:
        return root
    elif pid < root.pid:
        return search(root.left, pid)
    else:
        return search(root.right, pid)


# Main Program
root = None

root = insert(root, 103, "Rahul")
root = insert(root, 101, "Amit")
root = insert(root, 105, "Priya")
root = insert(root, 102, "Sneha")

print("Hospital Patient Records")
display(root)

pid = int(input("\nEnter Patient ID to Search: "))

result = search(root, pid)

if result:
    print("Patient Found:", result.name)
else:
    print("Patient Not Found")