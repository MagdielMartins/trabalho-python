# Microatividade 4

arquivo = open("loremipsum.txt", "r", encoding="utf-8")
conteudo = arquivo.read()
arquivo.close()

print("Conteúdo completo do arquivo:")
print(conteudo)


arquivo = open("loremipsum.txt", "r", encoding="utf-8")
primeira_linha = arquivo.readline()
arquivo.close()

print("\nPrimeira linha do arquivo:")
print(primeira_linha)


arquivo = open("loremipsum.txt", "r", encoding="utf-8")
tres_primeiros = arquivo.read(3)
arquivo.close()

print("\nTrês primeiros caracteres do arquivo:")
print(tres_primeiros)


print("\nLeitura usando with:")

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    conteudo_with = arquivo.read()
    print(conteudo_with)