class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None


    def insert_start(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

  
    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert_after(self, target, data):
        temp = self.head
        while temp:
            if temp.data == target:
                new_node = Node(data)
                new_node.next = temp.next
                temp.next = new_node
                return
            temp = temp.next
        print(target, "not found")

    def delete_start(self):
        if self.head:
            self.head = self.head.next

    
    def delete_end(self):
        if not self.head:
            return
        if not self.head.next:
            self.head = None
            return

        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None


    def delete_value(self, key):
        if not self.head:
            return
        if self.head.data == key:
            self.head = self.head.next
            return

        temp = self.head
        while temp.next:
            if temp.next.data == key:
                temp.next = temp.next.next
                return
            temp = temp.next
        print(key, "not found")

    
    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                print(key, "Found!")
                return
            temp = temp.next
        print(key, "Not Found")

  
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        self.head = prev


    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")



sll = SinglyLinkedList()

sll.insert_end(10)
sll.insert_end(30)
sll.insert_start(5)
sll.insert_after(10, 20)
sll.display()          
sll.search(20)         

sll.reverse()
sll.display()         
sll.delete_start()
sll.delete_end()
sll.delete_value(20)
sll.display()          
