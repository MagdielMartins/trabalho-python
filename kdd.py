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


def ordenar_palavras(palavras):
    inicio = time.time()

    palavras.sort()

    fim = time.time()
    tempo_execucao = fim - inicio

    return palavras, tempo_execucao


def salvar_palavras(nome_arquivo, palavras):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write("\n".join(palavras))


def main():
    try:
        palavras = carregar_palavras(ARQUIVO_ENTRADA)

        print("Palavras carregadas com sucesso.")
        print(f"Quantidade de palavras encontradas: {len(palavras)}")

        palavras_ordenadas, tempo = ordenar_palavras(palavras)

        print("\nPalavras ordenadas:")
        print(palavras_ordenadas)

        print(f"\nTempo de execução do método sort(): {tempo:.8f} segundos")

        salvar_palavras(ARQUIVO_SAIDA, palavras_ordenadas)

        print(f"\nArquivo '{ARQUIVO_SAIDA}' criado com sucesso!")

    except FileNotFoundError:
        print(f"Erro: o arquivo '{ARQUIVO_ENTRADA}' não foi encontrado.")

    except PermissionError:
        print("Erro: sem permissão para ler ou escrever arquivos.")

    except Exception as erro:
        print(f"Erro inesperado: {erro}")


if __name__ == "__main__":
    main()