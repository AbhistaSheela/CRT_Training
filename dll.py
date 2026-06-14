class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
class DoubleLL:
    def __init__(self):
        self.head=None
        self.tail=None
    def insertAtBegin(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
    def insertAtEnd(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            self.tail=new_node
        else:
            self.tail.next=new_node
            new_node.prev=self.tail
            self.tail=new_node
    def insertAtIndex(self,data,index):
        if index==0:
            self.insertAtBegin(data)
        position=0
        current_node=self.head 
        while current_node is not None and position!=index:
            position+=1
            prev_node=current_node
            current_node=current_node.next
        if current_node is not None:
            new_node=Node(data)
            new_node.prev=prev_node
            new_node.next=current_node
    def deleteAtBegin(self):
        if self.head is None:
            print("There is no queue")
        elif self.head.next is None:
            self.head=None
            return
        else: 
            item=self.head.data
            self.head=self.head.next
            return item
    def deleteAtEnd(self):
        if self.head is None:
            print("There is no List")
            current_node=self.head
        while current_node.next is not None:
            current_node=current_node.next
        current_node.next=None
        return
    def deleteAtIndex(self,index):
        if self.head is None:
            print("There is not list")
        else:
            position=0
            current_node=self.head
            while position!=index-1:
                current_node=current_node.next
                position+=1
            current_node.next=current_node.next.next

                