nums=[3,2,1,7,5,6,4]
min_heap=[]
for i in nums:
    heapq.happend(min_heap,i)
    if len(min_heap)>k:
        heapq.heappop(min_heap)
return min_heap[0]