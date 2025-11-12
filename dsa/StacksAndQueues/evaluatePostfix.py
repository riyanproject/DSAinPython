def evaluate_postfix(expr):
    stack = []   # Create an empty stack

    for ch in expr:   # Loop through each character in the expression
        if ch.isdigit():          # If the character is a number
            stack.append(int(ch)) # Push it onto the stack
        else:                     # If it's an operator (+, -, *, /)
            b = stack.pop()       # Pop the top value → this is the second operand
            a = stack.pop()       # Pop the next value → this is the first operand
            
            # Perform operation depending on the operator
            if ch == '+': stack.append(a + b)
            elif ch == '-': stack.append(a - b)
            elif ch == '*': stack.append(a * b)
            elif ch == '/': stack.append(a / b)

    return stack.pop()   # Final result remains on the stack
# Example usage:
if __name__ == "__main__":
    postfix_expr = "23*54*+9-"
    result = evaluate_postfix(postfix_expr)
    print(f"Result of postfix expression '{postfix_expr}' is: {result}")
