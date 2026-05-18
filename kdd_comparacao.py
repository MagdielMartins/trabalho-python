import time


ARQUIVO_ENTRADA = "entrada.txt"
ARQUIVO_SAIDA = "palavras_ordenadas.txt"


def carregar_palavras(nome_arquivo):
    palavras = list()

    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            termos = linha.split()

            for termo in termos:
                termo_limpo = termo.strip(".,;:!?()[]{}\"'").lower()

                if termo_limpo != "":
                    palavras.append(termo_limpo)

    return palavras


def bubble_sort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                auxiliar = array[j]
                array[j] = array[j + 1]
                array[j + 1] = auxiliar


def selection_sort(array):
    for i in range(len(array)):
        indice_menor = i

        for j in range(i + 1, len(array)):
            if array[j] < array[indice_menor]:
                indice_menor = j

        auxiliar = array[i]
        array[i] = array[indice_menor]
        array[indice_menor] = auxiliar


def medir_tempo(nome_metodo, funcao_ordenacao, lista_original):
    lista = lista_original.copy()

    inicio = time.time()
    funcao_ordenacao(lista)
    fim = time.time()

    tempo = fim - inicio

    print(f"\nResultado com {nome_metodo}:")
    print(lista)
    print(f"Tempo de execução: {tempo:.8f} segundos")

    return lista, tempo


def ordenar_com_sort(lista_original):
    lista = lista_original.copy()

    inicio = time.time()
    lista.sort()
    fim = time.time()

    tempo = fim - inicio

    print("\nResultado com sort():")
    print(lista)
    print(f"Tempo de execução: {tempo:.8f} segundos")

    return lista, tempo


def salvar_arquivo(nome_arquivo, palavras):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(palavras))


def main():
    try:
        palavras = carregar_palavras(ARQUIVO_ENTRADA)

        print("Palavras lidas do arquivo:")
        print(palavras)
        print(f"\nQuantidade de palavras: {len(palavras)}")

        lista_sort, tempo_sort = ordenar_com_sort(palavras)

        lista_bubble, tempo_bubble = medir_tempo(
            "Bubble Sort",
            bubble_sort,
            palavras
        )

        lista_selection, tempo_selection = medir_tempo(
            "Selection Sort",
            selection_sort,
            palavras
        )

        tempos = {
            "sort()": tempo_sort,
            "Bubble Sort": tempo_bubble,
            "Selection Sort": tempo_selection
        }

        melhor_metodo = min(tempos, key=tempos.get)

        print("\nComparação de desempenho:")
        for metodo, tempo in tempos.items():
            print(f"{metodo}: {tempo:.8f} segundos")

        print(f"\nMétodo com melhor desempenho: {melhor_metodo}")

        salvar_arquivo(ARQUIVO_SAIDA, lista_sort)

        print(f"\nArquivo '{ARQUIVO_SAIDA}' criado com sucesso!")

    except FileNotFoundError:
        print(f"Erro: o arquivo '{ARQUIVO_ENTRADA}' não foi encontrado.")

    except PermissionError:
        print("Erro: sem permissão para ler ou escrever arquivos.")

    except Exception as erro:
        print(f"Erro inesperado: {erro}")


if __name__ == "__main__":
    main()