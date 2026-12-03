class Queue:
    def __init__(self):
        self.queue = []

    # Insert element into queue
    def enqueue(self, data):
        self.queue.append(data)
        print(data, "inserted")

    # Remove element from queue
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            print(self.queue.pop(0), "removed")

    # Display front element
    def peek(self):
        if len(self.queue) == 0:
            print("Queue is Empty")
        else:
            print("Front element:", self.queue[0])

    # Display queue
    def display(self):
        print("Queue:", self.queue)


q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.peek()

q.dequeue()

q.display()