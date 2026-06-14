class Queue:
    def __init__(self,size=6):
        self.queue=[]
        self.size=size
    def enqueue(self,data):
        self.queue.append(data)
    def dequeue(self):
        return self.queue.pop(0)
    def is_empty(self):
        return len(self.queue)==0
    def is_full(self):  
        return len(self.size)
    def size(self):
        return len(self.queue)
    def front(self):
        return self.queue[-1]
    def display(self):
        if self.is_empty():
            print("NO QUEUE")
        else:
            print(self.queue)
    def halfnhalf(self):
        s=[]
        for i in range(len(self.queue)//2):
            s.append(self.queue)
        for i in range(len(self.queue)//2,len(self.queue)):
            s.append(self.queue.pop())
        return s
    from collections import deque
    def reverse_first_k(q,k):
        st=[]
        for i in range(k):
            st.append(queue.popleft())
        while st:
            queue.aooebd(st.pop())
        for st in range(len(queue)-k):
            queue.append(queue.popleft())
        return queue

    
queue=Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
queue.enqueue(4)
print(queue.halfnhalf())