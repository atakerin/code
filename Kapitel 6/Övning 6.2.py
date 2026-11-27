temperaturer = input('Skriv ett antal temperaturer som mätts vid samma tidpunkt på olika platser: ').split()
temp = [float(e) for e in temperaturer]
medel = sum(temp) / len(temp)
print(f'Medelvärdet är {medel}.')
print('temperaturer högre än medelvärdet:')
for i in range(0, len(temp)):
    if temp[i] > medel:
        print(f'station {i+1}: {temp[i]} grader.')