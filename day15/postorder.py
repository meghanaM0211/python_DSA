class TreeNode:
    def __init__(self,data):
        self.val=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None
    def insert(self,val,root):
        Node = TreeNode(val)
        if root is None:
            return Node
        
        if val<root.val:
            root.left=self.insert(val,root.left)
        elif val>root.val:
            root.right=self.insert(val,root.right)
        return root
    def postorder(self,root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.val)
bst=BST()
root=None
for i in [50,30,20,70,80]:
    root=bst.insert(i,root)
bst.postorder(root)            