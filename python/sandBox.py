import copy
a = [[10,20],30]
b = copy.copy(a)
print(a)
print(b)
a[1] = 40
a[0][0] = 100
print(a)
print(b)