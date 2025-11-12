"""🧱 STACK (LIFO — Last In, First Out)

Think of plates stacked in a pile — the last one placed is the first removed.

Operations:
	•	push(x) — Add element on top
	•	pop() — Remove top element
	•	peek() — View top element
	•	isEmpty() — Check if stack is empty"""
stack = []

# Push elements
stack.append(10)
stack.append(20)
stack.append(30)

# Pop element
stack.pop()   # removes 30

print("Stack:", stack)
print("Top element:", stack[-1])