front=0
rear=-1
size=0
eq=[None]*5
def enque(value):
    if(rear+1)==front:
    rear=(rear+1)%5
    eq=[rear]=value
    return True