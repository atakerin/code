tal = input('Skriv ett antal uppmätt värden: ').split()
med = [int(e) for e in tal]
sort = sorted(med)
s = len(sort)
if s % 2 != 0:
    print(sort[(s-1)//2])
    print('udda antal värden')
else:
    print((sort[s//2-1] + sort[s//2]) / 2)
    print('jämnt antal värden')