class Matriz:
    """Representa uma matriz e fornece operações para sua manipulação."""

    def __init__(self, dados):
        if not dados:
            raise ValueError("A matriz não pode estar vazia.")

        colunas = len(dados[0])

        if any(len(linha) != colunas for linha in dados):
            raise ValueError("Todas as linhas devem possuir o mesmo número de colunas.")

        self.dados = dados
        self.linhas = len(dados)
        self.colunas = colunas

    def linha(self, indice):
        """Retorna uma linha da matriz."""
        return [self.dados[indice]]

    def coluna(self, indice):
        """Retorna uma coluna da matriz."""
        return [[linha[indice]] for linha in self.dados]

    def __str__(self):
        """Define como a matriz será exibida."""
        return "\n".join(str(linha) for linha in self.dados)


def criar_matriz():
    matriz = []

    print("\n===== CADASTRO DE MATRIZ =====")

    try:
        linhas = int(input("Número de linhas: "))
        colunas = int(input("Número de colunas: "))

        if linhas <= 0 or colunas <= 0:
            raise ValueError("O número de linhas e colunas deve ser maior que zero.")

        print("\nInforme os valores da matriz:")

        for i in range(linhas):
            linha = []

            for j in range(colunas):
                valor = int(
                    input(f"  Valor [{i + 1}, {j + 1}]: ")
                )
                linha.append(valor)

            matriz.append(linha)

        print("\nMatriz cadastrada com sucesso!")

        return Matriz(matriz)

    except ValueError as erro:
        print(f"\nErro ao criar a matriz: {erro}")
        return None


def main():
    matriz_a: Matriz | None = None
    matriz_b: Matriz | None = None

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

            if opcao < 0 or opcao > 9:
                print("\nOpção inválida. Escolha uma opção entre 0 e 9.")
                continue

            match opcao:
                case 0:
                    print("\nEncerrando a calculadora...")
                    break

                case 1:
                    matriz_a = criar_matriz()

                case 2:
                    matriz_b = criar_matriz()

                case 3:
                    if matriz_a is None:
                        print("\nA Matriz A ainda não foi cadastrada.")
                    else:
                        print("\n===== MATRIZ A =====")
                        print(matriz_a)

                case 4:
                    if matriz_b is None:
                        print("\nA Matriz B ainda não foi cadastrada.")
                    else:
                        print("\n===== MATRIZ B =====")
                        print(matriz_b)


        except ValueError:
            print("\nEntrada inválida. Digite apenas números.")


if __name__ == "__main__":
    main()