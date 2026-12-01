a = []
while True:
    s = input('')
    if s == '':
        break
    ls = s.split()
    rad = [float(e) for e in ls]
    a.append(rad)

x = len(a)
for rad in a:
    if len(rad) != x:
        print('inte symetrisk')
        exit()
for i in range(0, x):
    for j in range(0, x):
        if a[i][j] != a[j][i]:
            print('inte symetrisk')
            exit()
print('symetrisk')