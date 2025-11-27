queue = []
front = -1
rear = -1

def is_empty():
    global front, rear
    return front == -1 or front > rear

def enqueue(item):
    global front, rear, queue
    if front == -1:
        front = 0
    rear += 1
    if rear < len(queue):
        queue[rear] = item
    else:
        queue.append(item)

def dequeue():
    global front, rear
    if is_empty():
        return None
    item = queue[front]
    front += 1
    return item

# Input
n = int(input())
arr = list(map(int, input().split()))[:n]

# Enqueue items
for i in range(n):
    enqueue(arr[i])

# Dequeue items
while not is_empty():
    print(dequeue())