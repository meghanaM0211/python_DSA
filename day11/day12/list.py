l1=[4,5,6,3,7,6]
class Node:
    def __init__(self,data):
        self.data=data
        self.next=next
def createlist(l1):
    head=None
    for i in l1:
        newNode=Node(i)
        if head is None:
            head=newNode
            return 
        

