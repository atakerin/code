total_prov = int(input('Hur många prov? '))
namn = []
poang = []
while True:
    a = input('Namn: ')
    if a == '':
        break
    namn.append(a)
    a = input('poäng: ')
    if a == '':
        break
    ls = a.split()
    l = [float(e) for e in ls]
    poang.append(l)
x = len(namn)

for i in range(0, x):
    mid = sum(poang[i])/total_prov
    print(f'Genomsnittspoäng för {namn[i]}: {mid:.2f}')
    
for j in range(0, x):
    tot = 0
    for k in range(0,x):
        tot += poang[j][i]
        print(f'Genomsnittspoäng på prov nr{i+1} är: {tot/x} {i+1}')