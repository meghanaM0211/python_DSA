l1=[4,5,6,7,8]
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
    def createlist(l1):
        head=None
        temp=head
        for i in l1:
            newNode=Node(i)
        if head is None:
            head=nextNode
            temp=head
        else:
            temp.next=newNode
            temp=newNode
        return head
createlist(l1)

