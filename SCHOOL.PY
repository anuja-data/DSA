class Node:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name
        self.left = None
        self.right = None


def insert(root, roll, name):
    if root is None:
        return Node(roll, name)

    if roll < root.roll:
        root.left = insert(root.left, roll, name)
    else:
        root.right = insert(root.right, roll, name)

    return root


def display(root):
    if root:
        display(root.left)
        print("Roll No:", root.roll, "Name:", root.name)
        display(root.right)


def search(root, roll):
    if root is None:
        return None

    if root.roll == roll:
        return root
    elif roll < root.roll:
        return search(root.left, roll)
    else:
        return search(root.right, roll)


# Main Program
root = None

root = insert(root, 103, "Anuja")
root = insert(root, 101, "Priya")
root = insert(root, 105, "Sneha")
root = insert(root, 102, "Rahul")

print("School Student Records")
display(root)

roll = int(input("\nEnter Roll Number: "))

result = search(root, roll)

if result:
    print("Student Found:", result.name)
else:
    print("Student Not Found")