import math
v = input('skriv in en vektor: ').split()
x = [float(e)**2 for e in v]
l = math.sqrt(sum(x))
print(f'längden av vektorn är: {l:.2f}')