from collections import deque

def modifyQueue(q, k):
    stack = []

    # Step 1: Push first K elements into a stack
    for _ in range(k):
        stack.append(q.popleft())

    # Step 2: Enqueue back the stack elements (reversed part)
    while stack:
        q.appendleft(stack.pop())

    # Step 3: Rotate the remaining elements to maintain original order
    q.rotate(-k)

    return q

# Input handling
N, K = map(int, input().split())
elements = list(map(int, input().split()))

# Create queue
q = deque(elements)

# Modify queue
result = modifyQueue(q, K)

# Output
print(*result)