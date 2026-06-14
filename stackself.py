class Stack:
    def __init__(self,max_size=5):
        self.stack=[]
        self.max_size=max_size
    def push(self,data):
        self.stack.append(data)
        print(f"pushed {data} to the stack")
    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        item=self.stack.pop()
        print(f"popped {item} from file")
        return item
    def peek(self):
        if self.is_empty():
            print("Stack is empty")
        return self.stack[-1]
    def is_empty(self):
        return len(self.stack)==0
    def size(self):
        return len(self.stack)
    def display(self):
        if self.is_empty():
            print("nothing")
        print(self.stack)
    def reverse(arr,n):
        st=[]
        for i in range(n):
            st.append(arr[i])
        i=0
        while(len(str)>0):
            arr[i]=str.pop()
            i+=1
        for i in range(n):
            print(arr[i],end=" ")
stack=Stack()
stack.push(1)
stack.push(2)
stack.push(3)
stack.push(4)
stack.push(5)
stack.push(6)
stack.push(7)
print(stack.pop())
print(stack.peek())
print(stack.size())
stack.display()
