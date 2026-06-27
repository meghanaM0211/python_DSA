#min heap
import heapq
nums=[7,1,4,3]
heapq.heapify(nums)
print(nums)

#2 smallest elements deleted min heap
import heapq
nums=[1,2,3,5,4]
min_heap=[]
for i in nums:
    heapq.heappush(min_heap,i)
for i in nums:
    print(min_heap[0],min_heap)
    heapq.heappop(min_heap)
    