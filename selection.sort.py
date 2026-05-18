# Microatividade 3

array = [44, 7, 16, 3, 83, 21, 5, 62, 12, 9, 31, 55, 1, 72, 17]

print("Array original:")
print(array)

for i in range(len(array)):
    indice_menor = i

    for j in range(i + 1, len(array)):
        if array[indice_menor] > array[j]:
            indice_menor = j

    auxiliar = array[i]
    array[i] = array[indice_menor]
    array[indice_menor] = auxiliar

print("\nArray ordenado com Selection Sort:")
print(array)