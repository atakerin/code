tal  = input('skirv en antal heltal: ').split()
ls = [int(e) for e in tal]

for i in range(0, len(tal)):
    if not tal[i] in tal[0:i]:
        print(tal[i], end=' ')