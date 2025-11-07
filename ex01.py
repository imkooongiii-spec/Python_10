# 과제 25

a = a = input().split()
b = list(map(int, input().split()))
date = dict(zip(a,b))

del date['alpha']
del date['delta']
print(date)
