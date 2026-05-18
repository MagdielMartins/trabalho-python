# Microatividade 1

numeros = [44, 7, 16, 3, 83, 21, 5, 62, 12, 9, 31, 55, 1, 72, 17]

print("Array de números original:")
print(numeros)

numeros.sort()

print("\nArray de números em ordem crescente:")
print(numeros)

numeros.sort(key=None, reverse=True)

print("\nArray de números em ordem decrescente:")
print(numeros)


dados_pessoais = ["nome", "dataNascimento", "cpf", "rg"]

print("\nArray de strings original:")
print(dados_pessoais)

dados_pessoais.sort()

print("\nArray de strings em ordem crescente:")
print(dados_pessoais)

dados_pessoais.sort(key=None, reverse=True)

print("\nArray de strings em ordem decrescente:")
print(dados_pessoais)