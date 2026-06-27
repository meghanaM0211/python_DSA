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
    def preorder(self,root):
        if root:
            print(root.val)
            self.preorder(root.left)
            self.preorder(root.right)
bst=BST()
root=None
for i in [50,30,20,70,80]:
    root=bst.insert(i,root)
bst.preorder(root)            