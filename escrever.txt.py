# Microatividade 5

arquivo = open("texto.txt", "w", encoding="utf-8")

texto = list()

texto.append("Primeira frase escrita no arquivo.")
texto.append("Segunda frase escrita no arquivo.")
texto.append("Terceira frase escrita no arquivo.")
texto.append("Python permite manipular arquivos de texto.")

for frase in texto:
    arquivo.write(frase + "\n")

arquivo.close()

print("Arquivo texto.txt criado com sucesso!")