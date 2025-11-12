s="hello"
s=s[::-1]
print(s)

#time complexity O(n)
#space complexity O(1)

def reverse_string(s):
    rev=""
    for ch in s:
        rev= ch + rev
    return rev

s="hello"
print(reverse_string(s))