import math
sorted_input=[]
with open('input1.txt') as f:
    for line in f:
        clean_line = line.strip()
        sorted_input.append(int(clean_line))
sorted_input.sort()

groups=[]
counter=1
prev = None
for i in sorted_input:
    if prev is None:
        prev=i
        continue
    if i==prev:
        counter+=1
    else:
        groups.append([prev,counter])
        counter=1
    prev=i
if prev is not None:
    groups.append([prev, counter])

top3 = sorted(groups, key=lambda x: x[1], reverse=True)[:3]
bottom3 = sorted(groups, key=lambda x: x[1])[:3]
print(math.prod(x[0] for x in top3))
print(math.prod(x[0] for x in bottom3))