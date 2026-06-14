class TreeNode:
    def __init__(self,val):
        self.left=None
        self.right=None
        self.val=val
def create_binarytree(arr,i,n):
    if i<=n:
        temp=TreeNode(arr[i-1])
        root=temp
        root.left=create_binarytree(arr,2*i,n)
        root.right=create_binarytree(arr,2*i+1,n)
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
def levelorder(root):
    if root is None:
        return []
    q=[]
    q.append(root)
    while q:
        root=q.pop(0)
        print(root.val,end=" ")
        if root.left is not None:
            q.append(root.left)
        if root.right is not None:
            q.append(root.right)
    return q
def search_pre(root,ele):
    if root is None:
        return False
    if root.val==ele:
        return True
    return search_pre(root.left,ele) or search_pre(root.right,ele)
def levelordersearch(root,ele):
    if root is None:
        return
    q=[]
    q.append(root)
    while q:
        node=q.pop(0)
        if node.left is not None:
            q.append(root.left)
        if node.right is not None:
            q.append(root.right)
        if node.val==ele:
            return True
    return False
def search_inorder(root, ele):
    if root is None:
        return False
    if search_inorder(root.left,ele):
        return True
    if root.val==ele:
        return True
    return search_inorder(root.right,ele)
def search_post(root,ele):
    if root is None:
        return
    if search_post(root.left,ele):
        return True
    if search_post(root.right,ele):
        return True
    if root.val==ele:
        return True
    return False
#main
arr=[3,6,9,12,3,4,5,8]
n=len(arr)
bt=create_binarytree(arr,1,n)
print("Preorder:")
preorder(bt)
print("\nPostorder")
postorder(bt)
print("\nInorder:")
inorder(bt)
print("preorder search")
print(search_pre(bt,9))
print("level order search")
print(levelordersearch(bt,9))
print("inorder search")
print(search_inorder(bt,9))
print("postorder search")
print(search_post(bt,9))