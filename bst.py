class BST:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None
def insert(root,val):
    if root is None:
        return BST(val)
    else:
        if root.val==val:
            return root
        elif root.val<val:
            root.right=insert(root.right,val)
        else:
            root.left=insert(root.left,val)
        return root
def preorder(root):
    if root is None:
        return
    print(root.val,end=" ")
    preorder(root.left)
    preorder(root.right)
def postorder(root):
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val,end=" ")
def inorder(root):
    if root is None:
        return
    inorder(root.left)
    print(root.val,end=" ")
    inorder(root.right)
def search(root,ele):
    if root is None:
        return False
    if root.val==ele:
        return True
    return search(root.left,ele) or search(root.right,ele)
def min(root):
    if root.left is not None:
        root=root.left
    return root 
def max(root):
    if root.right is not None:
        root=root.right
    return root
def delete(root,key):
    if root is None:
        return 
    if key<root.val:
        root.left=delete(root.left,key)
    elif key>root.val:
        root.right=delete(root.right,key)
    else:
        if root.left is None:
            temp=root.right
            return temp
        elif root.right is None:
            temp=root.left
            return temp
        temp=min(root.right)
        root.val=temp.val
        root.right=delete(root.right,temp.val)
    return root
def update(root,key,newval):
    root=delete(root,key)
    root=insert(root,newval)
    return root
arr=[8,3,10,1,6,14,4,7]
root=BST(arr[0])
for i in range(1,len(arr)):
    root=insert(root,arr[i])
print("inorder:")
inorder(root)
print("\npreorder:")
preorder(root)
print("\npostorder:")
postorder(root)
print("\nsearch:")
print(search(root,10))
print("\nmin:")
print(min(root).val)
print("\nmax:")
print(max(root).val)
print("\ndelete:")
root=delete(root,10)
inorder(root)
print("\nupdate:")
root=update(root,10,15)
inorder(root)