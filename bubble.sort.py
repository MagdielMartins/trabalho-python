# Microatividade 2

def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                auxiliar = array[j]
                array[j] = array[j + 1]
                array[j + 1] = auxiliar


array = [44, 7, 16, 3, 83, 21, 5, 62, 12, 9, 31, 55, 1, 72, 17]

print("Array original:")
print(array)

bubbleSort(array)

print("\nArray ordenado com Bubble Sort:")
print(array)