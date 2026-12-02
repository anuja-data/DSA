class Queue:
    def __init__(self, size):
        self.items = []                 # list stores the queue elements
        self.size = size                # maximum size of the queue

    def is_empty(self):
        return len(self.items) == 0     # True if no element

    def is_full(self):
        return len(self.items) == self.size

    # Enqueue operation (add at rear)
    def enqueue(self, data):
        if self.is_full():
            print("Queue is full")
        else:
            self.items.append(data)

    # Dequeue operation (remove from front)
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.items.pop(0)        # remove the first element

    # Front and Rear
    def front(self):
        if self.is_empty():
            return None
        return self.items[0]            # first element

    def rear(self):
        if self.is_empty():
            return None
        return self.items[-1]           # last element

    def display(self):
        print("Front ->", self.items, "<- Rear")


print("1. Queue using list")
q = Queue(3)                            # creates Queue obj with size 3
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)                           # queue is full
q.display()
print("Front:", q.front(), "Rear:", q.rear())
print("Dequeued:", q.dequeue())
q.display()
print("isEmpty:", q.is_empty(), "| isFull:", q.is_full())