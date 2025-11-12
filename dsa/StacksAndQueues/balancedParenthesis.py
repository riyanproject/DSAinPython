def balancedParenthesis(s):
    stack = []
    for ch in s:
        if ch in "({[":          #if opening bracket, push to stack
            stack.append(ch)
        else:                   #if closing bracket, check for matching opening bracket
            if not stack:
                return False
            top = stack.pop()
            if (ch == ')' and top != '(') or \
               (ch == '}' and top != '{') or \
               (ch == ']' and top != '['):
                return False
    return not stack