import numpy as np
t=np.loadtxt('txt.txt',comments='#')

print(t.mean())
print(t.min())
print(t.max())

print((t>25).sum())
print((t<18).sum())

a=t.reshape(10,24)
print(a.mean(axis=1))

b=a.max(axis=1)
print(b)

mean_t=t.mean()
std_t=t.std()
anom=np.abs(t-mean_t)>3*std_t
print(anom.sum())
print(t[anom])
