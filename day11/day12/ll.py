class Node:
    def __init__(self,data):
        self.data=data
        self.next=next
Node1=Node(10)
Node2=Node(20)
Node3=Node(30)
Node1.data=40
Node2.data=50
Node3.data=60
Node1.next=Node2
Node1.next=Node3
print(Node1.next.data)
