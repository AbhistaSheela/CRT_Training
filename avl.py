class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        self.height=1
class AVL:
    def __init__(self):
        self.root=None
    def height(self,node):
        if node is None:
            return 0
        return node.height
    def getBalance(self,node):
        if node is None:
            return 0
        return self.height(node.left)-self.height(node.right)
    def leftrotate(self,z):
        y=z.right
        T2=y.left
        y.left=z
        z.right=T2
        z.height=1+max(self.height(z.left),self.height(z.right))
        y.height=1+max(self.height(y.left),self.height(y.right))
        return y
    def rightrotate(self,z):
        y=z.left
        T3=y.right
        y.right=z
        z.left=T3
        z.height=1+max(self.height(z.left),self.height(z.right))
        y.height=1+max(self.height(y.left),self.height(y.right))
        return y 
    def insert(self,key):
        if self.root is None:
            self.root=Node(key)
            return
        else:
            self.root=self._insert(self.root,key)
    def _insert(self,node,key):
        if node is None:
            return Node(key)
        elif key<node.data:
            node.left=self._insert(node.left,key)
        else:   
            node.right=self._insert(node.right,key)
        node.height=1+max(self.height(node.left),self.height(node.right))
        balance=self.getBalance(node)
        if balance>1 and key<node.left.data:
            return self.rightrotate(node)
        elif balance<-1 and key>node.right.data:
            return self.leftrotate(node)
        elif balance>1 and key>node.left.data:
            node.left=self.leftrotate(node.left)
            return self.rightrotate(node)
        elif balance<-1 and key<node.right.data:
            node.right=self.rightrotate(node.right)
            return self.leftrotate(node)
        return node
    def delete(self,key):
        self.root=self._delete(self.root,key)
        return self.root
    def _delete(self,node,key):
        if node is None:    
            return node
        elif key<node.data: 
            node.left=self._delete(node.left,key)
        elif key>node.data:
            node.right=self._delete(node.right,key)
        else:
            if node.left is None and node.right is None:
                return None
            elif node.left is None:
                temp=node.right
                return temp
            elif node.right is None:
                temp=node.left
                return temp
            else:
                temp=self.min(node.right)
                node.data=temp.data
                node.right=self._delete(node.right,temp.data)   
        if node is None:
            return node
        node.height=1+max(self.height(node.left),self.height(node.right))
        balance=self.getBalance(node)
        if balance>1 and self.getBalance(node.left)>=0:
            return self.rightrotate(node)
        if balance<-1 and self.getBalance(node.right)<=0:
            return self.leftrotate(node)
        if balance>1 and self.getBalance(node.left)<0:
            node.left=self.leftrotate(node.left)
            return self.rightrotate(node)
        if balance<-1 and self.getBalance(node.right)>0:
            node.right=self.rightrotate(node.right)
            return self.leftrotate(node)
        return node
    def min(self,node):
        if node.left is None:
            return node
        else:
            return self.min(node.left)
        return node
    def max(self,node):
        if node.right is None:
            return node
        else:
            return self.max(node.right)
        return node
    def preorder(self,node):
        if node is None:
            return
        print(node.data,end=" ")
        self.preorder(node.left)
        self.preorder(node.right)   
        return
    def inorder(self,node):
        if node is None:
            return
        self.inorder(node.left)
        print(node.data,end=" ")
        self.inorder(node.right)
        return
    def postorder(self,node):
        if node is None:
            return
        self.postorder(node.left)
        self.postorder(node.right)
        print(node.data,end=" ")
        return
    