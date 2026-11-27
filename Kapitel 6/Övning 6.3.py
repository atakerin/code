l = input('lista: ').split()
t = tuple(input('tuple: ').split())

tl = list(t)
if l == tl:
    print('Ja')
else:
    print('Nej')