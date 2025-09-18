lista = [1,2,3,4,5,6,7,8,9,10]
print(lista)
lista2 = [1, 2, 3, '4', True]
print(lista2)
lista3 = [12,[1, 2, 3, 4, 5],'a']
print(lista3)
lista4 = list(range(0, 11))
print(lista4)

print(len(lista))

lista[0] = 4
print(lista)

for n in range(0, len(lista4)):
   print(lista4[n])