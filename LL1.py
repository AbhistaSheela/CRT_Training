class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def insertAtBegin(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def insertAtIndex(self,data,index):
        if index==0:
            self.insertAtBegin(data)
            return
        position=0
        current_node=self.head
        while current_node is not None and position!=index:
            position+=1
            current_node=current_node.next
        if current_node is not None:
            new_node=Node(data)
            new_node.next=current_node.next
            current_node.next=new_node
        else:
            print("Index not present")
    def insertAtEnd(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head =new_node
            return
        current_node=self.head
        while current_node.next is not None:
            current_node=current_node.next
        current_node.next=new_node
    def deleteNodeBegin(self):
        if self.head is None:
            print("Empty List")
            return
        elif self.head.next is None:
            self.head=None
            return
        else:
            self.head=self.head.next
            return
    def deleteNodeEnd(self):
        if self.head is None:
            print("Empty List")
            return
        else:
            current_node=self.head
            while current_node.next.next is not None:
                current_node=current_node.next
            current_node.next=None
            return
    def deleteNodeIndex(self,index):
        if self.head is None:
            print("Nothing to delete")
        else:
            current_node=self.head
            position=0
            while position!=index-1:
                current_node=current_node.next
                position+=1
            current_node.next=current_node.next.next
            return        
    def display(self):    
        if self.head is None:
            print("Empty list")
        current_node=self.head
        while current_node:
            print(current_node.data)
            current_node=current_node.next  
        return
llist=LinkedList()
llist.insertAtEnd(7)
llist.insertAtEnd(6)
llist.insertAtEnd(5)
llist.insertAtBegin(4)
llist.insertAtIndex(2,1)
llist.deleteNodeBegin()
llist.deleteNodeEnd()
llist.display()