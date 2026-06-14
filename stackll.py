class Node:
    def __init__(self, data):
        self.data=data
        self.next=None
class StackLL:
    def __init__(self):
        self.head=None
        self.size=0
    def push(self, data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
        self.size+=1
    def pop(self):
        if self.is_empty():
            return None
        data=self.head.data
        self.head=self.head.next
        self.size-=1
        return data
    def peek(self):
        if self.is_empty():
            return None
        return self.head.data
    def is_empty(self):
        return self.size==0
    def __len__(self):
        return self.size
    
stackk=StackLL()
stackk.push(10)
stackk.push(20)
stackk.push(30)
stackk.push(40)
print(stackk.pop())
print(stackk.peek())
