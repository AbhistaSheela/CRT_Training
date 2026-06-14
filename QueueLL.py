class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class QueueLL:
    def __init__(self):
        self.front=self.rear=None
        self.size=0
    def enqueue(self,data):
        new_node=Node(data)
        if self.front is None:
            self.front=new_node
            self.rear=new_node
            return
        else:
            self.rear.next=new_node
            self.rear=new_node
            self.size+=1
    def dequeue(self):
        if self.front is None:
            print("Nothing present in queue")
        else:
            data=self.front.data
            self.front=self.front.next
        self.size-=1
        return data
    def display(self):
        if self.front is None:
            print("queue is empty")
            return
        temp=self.front
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next  
queuee=QueueLL()
queuee.enqueue(4)
queuee.enqueue(5)
queuee.enqueue(7)
queuee.dequeue()
queuee.display()


