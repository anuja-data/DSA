class Node:
    def __init__(self, pid, name, priority):
        self.pid = pid
        self.name = name
        self.priority = priority
        self.next = None


class PriorityQueue:
    def __init__(self):
        self.front = None

  
    def enqueue(self, pid, name, priority):
        new_node = Node(pid, name, priority)

        
        if self.front is None or priority < self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            temp = self.front
            while temp.next and temp.next.priority <= priority:
                temp = temp.next
            new_node.next = temp.next
            temp.next = new_node

        print(f"Added: {name} (Priority {priority})")

    
    def display_next(self):
        if self.front is None:
            print("No patients waiting")
            return
        print(f"Next Patient -> ID: {self.front.pid}, Name: {self.front.name}, Priority: {self.front.priority}")

   
    def dequeue(self):
        if self.front is None:
            print("No patients to treat (Queue is empty)")
            return
        print(f"Treated & Removed -> ID: {self.front.pid}, Name: {self.front.name}, Priority: {self.front.priority}")
        self.front = self.front.next


    def display_all(self):
        if self.front is None:
            print("No patients waiting")
            return
        print("Waiting Patients (Priority Order):")
        temp = self.front
        while temp:
            print(f"[ID: {temp.pid} | {temp.name} | Priority: {temp.priority}]")
            temp = temp.next

pq = PriorityQueue()

pq.enqueue(101, "Rahul", 3)    
pq.enqueue(102, "Sneha", 1)    
pq.enqueue(103, "Amit", 2)     

pq.display_all()
pq.display_next()
pq.dequeue()
pq.display_all()
