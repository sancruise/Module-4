f = open("story.txt", "r")
count = 0
for line in f:
    if line[0] != 'T':
        count = count + 1
f.close()
print("Number of lines not starting with 'T':", count)
