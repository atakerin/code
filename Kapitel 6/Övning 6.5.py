import math 

tal = input('Skriv tal: ').split()
talen = [float(e) for e in tal]
n = len(talen)

sum = 0
for x in talen:
    sum += x
m = sum / n


sum = 0
for x in talen:
    sum += (x - m) **2
s = math.sqrt(sum/n)

print(s)
