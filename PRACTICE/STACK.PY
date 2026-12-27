class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
        self.count=0
        self.max_size=8

    def is_empty(self):
        return self.top is None

    def push(self,new_node):
        if self.count == self.max_size:
            print("stack is overflow..")
        else:
            new_node.next=self.top
            self.top=new_node
            self.count +=1

    def pop(self):
        if self.top is None:
            print("stack is empty")
        else:
            temp=self.top
            print("popped element",temp.data)
            self.top=self.top.next
            temp=None
            self.count -=1

    def search(self,key):
        temp=self.top
        while temp is not None:
            if temp.data==key:
                print("element found",temp.data)
                return
            temp=temp.next
        print("element Not Found")

    def print(self):
        if self.top is None:
            print("stack is empty")
        else:
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next

st=Stack()
st.push(Node(89))
st.push(Node(36))
st.push(Node(26))
st.push(Node(16))
st.push(Node(11))
st.print()
st.pop()
st.search(36)
print("stack",st.count)