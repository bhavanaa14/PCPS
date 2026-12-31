a = "listen"
b = "silent"

d1 = {}
d2 = {}

for i in a:
    d1[i] = d1.get(i, 0) + 1

for i in b:
    d2[i] = d2.get(i, 0) + 1

if d1 == d2:
    print("Strings are anagrams")
else:
    print("Strings are not anagrams")