# Queue = FIFO (First In First Out)
# Add at the REAR (back), remove from the FRONT.


# ===================== 1. QUEUE USING LIST =====================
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


# ===================== 2. CIRCULAR QUEUE =====================
# The last position joins back to position 0 (using % size)
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.data = [None] * size       # fixed size list
        self.front = -1                 # -1 means queue is empty
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def enqueue(self, x):
        if self.is_full():
            print("Circular queue is full")
            return
        if self.is_empty():
            self.front = 0                          # first element
        self.rear = (self.rear + 1) % self.size     # % size goes back to 0 after the end
        self.data[self.rear] = x

    def dequeue(self):
        if self.is_empty():
            print("Circular queue is empty")
            return None
        x = self.data[self.front]
        if self.front == self.rear:                 # it was the only element
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size
        return x

    def display(self):
        if self.is_empty():
            print("Queue is empty")
            return
        i = self.front
        while True:
            print(self.data[i], end=" ")
            if i == self.rear:                      # reached the rear -> stop
                break
            i = (i + 1) % self.size
        print()


print("\n2. Circular queue")
cq = CircularQueue(3)
cq.enqueue(1)
cq.enqueue(2)
cq.enqueue(3)
cq.enqueue(4)                           # queue is full
print("Dequeued:", cq.dequeue())        # space at the start is free now
cq.enqueue(4)                           # 4 goes to the free space (wrap around)
cq.display()


# ===================== 3. PRIORITY QUEUE =====================
# Smaller number = higher priority. Highest priority leaves first.
class PriorityQueue:
    def __init__(self):
        self.items = []                 # each item is (priority, value)

    def enqueue(self, value, priority):
        self.items.append((priority, value))
        self.items.sort()               # smallest priority number comes to the front

    def dequeue(self):
        if len(self.items) == 0:
            print("Priority queue is empty")
            return None
        return self.items.pop(0)[1]     # remove the highest priority element

    def display(self):
        print(self.items)


print("\n3. Priority queue")
pq = PriorityQueue()
pq.enqueue("Normal patient", 3)
pq.enqueue("Emergency patient", 1)
pq.enqueue("Urgent patient", 2)
pq.display()
print("Dequeued:", pq.dequeue())        # Emergency patient comes out first
print("Dequeued:", pq.dequeue())


# ===================== 4. DEQUE (Double Ended Queue) =====================
# Insert and delete are possible at BOTH ends.
class Deque:
    def __init__(self):
        self.items = []

    def add_front(self, x):
        self.items.insert(0, x)         # insert at front

    def add_rear(self, x):
        self.items.append(x)            # insert at rear

    def remove_front(self):
        if len(self.items) == 0:
            print("Deque is empty")
            return None
        return self.items.pop(0)        # delete from front

    def remove_rear(self):
        if len(self.items) == 0:
            print("Deque is empty")
            return None
        return self.items.pop()         # delete from rear

    def display(self):
        print(self.items)


print("\n4. Deque")
d = Deque()
d.add_rear(20)
d.add_front(10)
d.add_rear(30)
d.display()
print("Removed from front:", d.remove_front())
print("Removed from rear:", d.remove_rear())
d.display()


# ===================== 5. QUEUE USING LINKED LIST =====================
class ListNode:
    def __init__(self, data):
        self.data = data                # store node value
        self.next = None                # link to next node


class LinkedQueue:
    def __init__(self):
        self.front = None               # first node (remove from here)
        self.rear = None                # last node (add here)

    def is_empty(self):
        return self.front is None

    def enqueue(self, data):
        new_node = ListNode(data)
        if self.rear is None:           # empty queue -> new node is front and rear
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node   # last node points to the new node
            self.rear = new_node        # new node is the new rear

    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        data = self.front.data
        self.front = self.front.next    # front moves to the next node
        if self.front is None:          # queue became empty
            self.rear = None
        return data

    def display(self):
        temp = self.front
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


print("\n5. Queue using linked list")
lq = LinkedQueue()
lq.enqueue(5)
lq.enqueue(6)
lq.enqueue(7)
lq.display()
print("Dequeued:", lq.dequeue())
lq.display()


# ===================== 6. QUEUE USING STACKS =====================
# A stack is LIFO. Moving items from stack1 to stack2 reverses the order,
# and that gives FIFO.
class QueueUsingStack:
    def __init__(self):
        self.stack1 = []                # enqueue pushes here
        self.stack2 = []                # dequeue pops from here

    def enqueue(self, x):
        self.stack1.append(x)           # push on stack1

    def dequeue(self):
        if len(self.stack2) == 0:                   # stack2 empty -> fill it
            while len(self.stack1) > 0:
                self.stack2.append(self.stack1.pop())   # order gets reversed
        if len(self.stack2) == 0:
            print("Queue is empty")
            return None
        return self.stack2.pop()        # top of stack2 = oldest element


print("\n6. Queue using stacks")
qs = QueueUsingStack()
qs.enqueue("a")
qs.enqueue("b")
qs.enqueue("c")
print("Dequeued:", qs.dequeue())        # a (first in, first out)
print("Dequeued:", qs.dequeue())        # b
