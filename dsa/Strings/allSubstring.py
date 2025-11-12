def allSubstrings(s):
    n=len(s)
    for i in range (n):
        for j in range (i,n+1):
            print(s[i:j])  #remember

# Example usage
s = "abc"
allSubstrings(s)