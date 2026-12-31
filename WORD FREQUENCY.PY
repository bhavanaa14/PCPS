s = "python is easy and python is powerful"

words = s.split()

d = {}

for i in words:
    if i in d:
        d[i] = d[i] + 1
    else:
        d[i] = 1

print("Word frequency:", d)