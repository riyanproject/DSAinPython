from collections import deque

queue = deque()

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

# Dequeue
queue.popleft()

print("Queue:", queue)
print("Front element:", queue[0])

#real-life queue simulation (processing jobs)
from collections import deque

queue = deque(["Job1", "Job2", "Job3"])

while queue:
    job = queue.popleft()
    print(f"Processing {job}")