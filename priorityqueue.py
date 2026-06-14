#The heap module in python provides a heap queue algorithm implementation. 
#It allows it to by priority, and when dequeued, the element with lowest priority value to be removed first.
#It is used in efficient priority queue implementations. Automatic Sorting is done on the basis of priority. Faster Operations. Useful Algorithms. 
import heapq
priority_queue = []
heapq.heappush(priority_queue, (2, 'Task 1'))
heapq.heappush(priority_queue, (1, 'Task 2'))
heapq.heappush(priority_queue, (3, 'Task 3'))
print(priority_queue)
while priority_queue:
    print("Dequeued:",heapq.heappop[priority_queue])
    