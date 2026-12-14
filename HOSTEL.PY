class Node:
    def __init__(self, room, name):
        self.room = room
        self.name = name
        self.left = None
        self.right = None


def insert(root, room, name):
    if root is None:
        return Node(room, name)

    if room < root.room:
        root.left = insert(root.left, room, name)
    else:
        root.right = insert(root.right, room, name)

    return root


def display(root):
    if root:
        display(root.left)
        print("Room No:", root.room, "Student:", root.name)
        display(root.right)


def search(root, room):
    if root is None:
        return None

    if root.room == room:
        return root
    elif room < root.room:
        return search(root.left, room)
    else:
        return search(root.right, room)


# Main Program
root = None

root = insert(root, 103, "Anuja")
root = insert(root, 101, "Priya")
root = insert(root, 105, "Sneha")
root = insert(root, 102, "Rahul")

print("Hostel Management System")
display(root)

room = int(input("\nEnter Room Number: "))

result = search(root, room)

if result:
    print("Student Found:", result.name)
else:
    print("Room Not Found")