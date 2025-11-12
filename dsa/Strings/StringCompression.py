def StringCompression(s):
    compressed = ""
    count = 1
    for i in range (1,len(s)):
        if s[i] == s[i-1]:      #if same letter, increase count
            count += 1
        else:
            compressed += s[i-1] + str(count) #letter and count added ex: a2
            count = 1 #count reset
    compressed += s[-1] + str(count) #last letter and count added
    return compressed if len(compressed) < len(s) else s
# Example usage
s = "aabcccccaaa"
print(StringCompression(s)) 