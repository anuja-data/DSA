class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0
        self.max_size = 8

    def is_empty(self):
        return self.front is None


    def enqueue(self, new_node):
        if self.count == self.max_size:
            print("Queue is Full (Overflow)..")
            return
        if self.rear is None:          
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.count += 1


    def dequeue(self):
        if self.front is None:
            print("Queue is Empty (Underflow)")
            return
        temp = self.front
        print("Removed element:", temp.data)
        self.front = self.front.next

        if self.front is None:         
            self.rear = None
        temp = None
        self.count -= 1

    def search(self, key):
        temp = self.front
        while temp is not None:
            if temp.data == key:
                print("Element found:", temp.data)
                return
            temp = temp.next
        print("Element Not Found")

    
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return
        temp = self.front
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

q = Queue()
q.enqueue(Node(10))
q.enqueue(Node(20))
q.enqueue(Node(30))
q.enqueue(Node(40))

print("Queue elements:")
q.display()

q.dequeue()
q.search(30)
print("Total elements:", q.count)
q.display()
