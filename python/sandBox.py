import sys

a = []
b = []

a.append(b)
b.append(a)

print(sys.getrefcount(a))