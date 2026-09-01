"""Módulo com a interface de linha de comando (CLI) da calculadora.

Contém o formulário de cadastro de matrizes (criar_matriz) e o laço
principal do menu interativo (main).
"""

from .matriz import Matriz
from .operacoes import OperacoesMatriz


def criar_matriz():
    """Solicita ao usuário as dimensões e os valores de uma matriz.

    Returns:
        Matriz | None: a matriz criada ou None em caso de erro de entrada.
    """
    matriz = []

    print("\n===== CADASTRO DE MATRIZ =====")

    try:
        linhas = int(input("Número de linhas: "))
        colunas = int(input("Número de colunas: "))

        # Dimensões inválidas (zero ou negativas).
        if linhas <= 0 or colunas <= 0:
            raise ValueError("O número de linhas e colunas deve ser maior que zero.")

        print("\nInforme os valores da matriz:")

        # Lê os valores, linha por linha.
        for i in range(linhas):
            linha = []

            for j in range(colunas):
                # Lê cada valor tratando entradas não numéricas.
                valor = int(
                    input(f"  Valor [{i + 1}, {j + 1}]: ")
                )
                linha.append(valor)

            matriz.append(linha)

        print("\nMatriz cadastrada com sucesso!")
        return Matriz(*matriz)

    except ValueError as erro:
        # Captura tantos erros de conversão (digitação) quanto de validação.
        print(f"\nErro ao criar a matriz: {erro}")
        return None


def main():
    """Executa o menu interativo da Calculadora de Matrizes."""
    # Matrizes armazenadas em memória durante a sessão.
    matriz_a: Matriz | None = None
    matriz_b: Matriz | None = None

    # Instância única das operações.
    operacoes = OperacoesMatriz()

    while True:
        print("\n" + "=" * 40)
        print("       CALCULADORA DE MATRIZES")
        print("=" * 40)

        print("1 - Cadastrar Matriz A")
        print("2 - Cadastrar Matriz B")
        print("3 - Exibir Matriz A")
        print("4 - Exibir Matriz B")
        print("5 - Somar A + B")
        print("6 - Subtrair A - B")
        print("7 - Multiplicar A x B")
        print("8 - Multiplicar Matriz A por escalar")
        print("9 - Transpor Matriz A")
        print("0 - Sair")

        print("\n" + "-" * 40)

        try:
            opcao = int(input("Escolha uma opção: "))

            # Valida o intervalo de opções válidas.
            if opcao < 0 or opcao > 9:
                print("\nOpção inválida. Escolha uma opção entre 0 e 9.")
                continue

            match opcao:
                case 0:
                    # Encerra o programa.
                    print("\nEncerrando a calculadora...")
                    break

                case 1:
                    # Cadastra uma nova matriz A.
                    matriz_a = criar_matriz()

                case 2:
                    # Cadastra uma nova matriz B.
                    matriz_b = criar_matriz()

                case 3:
                    # Exibe a matriz A, caso exista.
                    if matriz_a is None:
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        print("\n===== MATRIZ A =====")
                        print(matriz_a)

                case 4:
                    # Exibe a matriz B, caso exista.
                    if matriz_b is None:
                        print("\n Cadastre Matriz B primeiro")

                    else:
                        print("\n===== MATRIZ B =====")
                        print(matriz_b)

                case 5:
                    # Soma A + B.
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.somar(matriz_a, matriz_b)
                            print("\n===== RESULTADO A + B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 6:
                    # Subtrai B de A (A - B).
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.subtrair(matriz_a, matriz_b)
                            print("\n===== RESULTADO A - B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 7:
                    # Multiplica A por B (A x B).
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.multiplicar(matriz_a, matriz_b)
                            print("\n===== RESULTADO A x B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 8:
                    # Multiplica a matriz A por um escalar.
                    if matriz_a is None:
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        try:
                            escalar = int(
                                input("\nDigite o valor do escalar: ")
                            )
                            resultado = operacoes.multiplicar_escalar(matriz_a, escalar)
                            print("\n===== MATRIZ A x ESCALAR =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 9:
                    # Calcula a transposta da matriz A.
                    if matriz_a is None:
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        try:
                            resultado = operacoes.transpor(matriz_a)
                            print("\n===== MATRIZ A TRANSPOSTA =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

        except ValueError:
            # Entrada do menu não numérica.
            print("\nEntrada inválida. Digite apenas números.")


if __name__ == "__main__":
    main()