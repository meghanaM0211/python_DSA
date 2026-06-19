from collections import deque

q=deque()
q.append(10)#enqueue
q.append(20)
q.append(30)
print(q.popleft())#deueue
print(q[0]) #peek