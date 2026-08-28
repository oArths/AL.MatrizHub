class Matriz:
    """Representa uma matriz e fornece operações para sua manipulação"""

    def __init__(self, *dados):
        if not dados:
            raise ValueError("A matriz não pode estar vazia.")

        colunas = len(dados[0])

        if colunas == 0:
            raise ValueError("A matriz não pode possuir linhas vazias.")

        if any(len(linha) != colunas for linha in dados):
            raise ValueError("Todas as linhas devem possuir o mesmo número de colunas.")

        self.dados = dados
        self.linhas = len(dados)
        self.colunas = colunas

    def linha(self, indice):
        """Retorna uma linha da matriz"""
        return list(self.dados[indice])

    def coluna(self, indice):
        """Retorna uma coluna da matriz"""
        return [linha[indice] for linha in self.dados]

    def __str__(self):
        """Define como a matriz será exibida."""
        return "\n".join(str(linha) for linha in self.dados)


class OperacoesMatriz:
    """Realiza operações básicas entre matrizes."""

    def somar(self, matriz_a, matriz_b):
        """Soma a Matriz A com a Matriz B"""
        if (matriz_a.linhas != matriz_b.linhas or matriz_a.colunas != matriz_b.colunas):
            raise ValueError("As matrizes devem possuir o mesmo tamanho.")

        resultado = []

        for i in range(matriz_a.linhas):
            linha = []

            for j in range(matriz_a.colunas):

                linha.append(matriz_a.dados[i][j] + matriz_b.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)

    def subtrair(self, matriz_a, matriz_b):
        """Subtrai a Matriz B da Matriz A"""
        if (
            matriz_a.linhas != matriz_b.linhas
            or matriz_a.colunas != matriz_b.colunas
        ):
            raise ValueError("As matrizes devem possuir o mesmo tamanho.")

        resultado = []

        for i in range(matriz_a.linhas):

            linha = []

            for j in range(matriz_a.colunas):

                linha.append(matriz_a.dados[i][j] - matriz_b.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)

    def multiplicar(self, matriz_a, matriz_b):
        """Multiplica a Matriz A pela Matriz B"""
        if matriz_a.colunas != matriz_b.linhas:

            raise ValueError("O número de colunas da Matriz A deve ser igual ao número de linhas da Matriz B.")

        resultado = []

        for i in range(matriz_a.linhas):
            linha = []

            for j in range(matriz_b.colunas):
                valor = 0
                for k in range(matriz_a.colunas):
                    valor += (
                        matriz_a.dados[i][k]
                        * matriz_b.dados[k][j]
                    )
                linha.append(valor)
            resultado.append(linha)

        return Matriz(*resultado)

    def multiplicar_escalar(self, matriz, escalar):
        """Multiplica uma matriz por um número"""

        resultado = []

        for i in range(matriz.linhas):
            linha = []

            for j in range(matriz.colunas):
                linha.append(matriz.dados[i][j] * escalar)

            resultado.append(linha)

        return Matriz(*resultado)
    
    def transpor(self, matriz):
        """Retorna a matriz transposta."""
        resultado = []

        for j in range(matriz.colunas):
            linha = []

            for i in range(matriz.linhas):
                linha.append(matriz.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)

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
        return Matriz(*matriz)

    except ValueError as erro:
        print(f"\nErro ao criar a matriz: {erro}")
        return None


def main():
    matriz_a: Matriz | None = None
    matriz_b: Matriz | None = None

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
            if opcao < 0 or opcao > 9:
                print("\nOpção inválida.Escolha uma opção entre 0 e 9.")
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
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        print("\n===== MATRIZ A =====")
                        print(matriz_a)

                case 4:
                    if matriz_b is None:
                       print("\n Cadastre Matriz Bprimeiro")

                    else:
                        print("\n===== MATRIZ B =====")
                        print(matriz_b)

                case 5:
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.somar(matriz_a,matriz_b)
                            print("\n===== RESULTADO A + B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 6:
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.subtrair(matriz_a,matriz_b)
                            print("\n===== RESULTADO A - B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 7:
                    if matriz_a is None or matriz_b is None:
                        print("\nCadastre as Matrizes A e B primeiro.")

                    else:
                        try:
                            resultado = operacoes.multiplicar(matriz_a,matriz_b)
                            print("\n===== RESULTADO A x B =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 8:
                    if matriz_a is None:
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        try:
                            escalar = int(
                                input("\nDigite o valor do escalar: "))
                            resultado = operacoes.multiplicar_escalar(matriz_a,escalar)
                            print("\n===== MATRIZ A x ESCALAR =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")

                case 9:
                    if matriz_a is None:
                        print("\n Cadastre Matriz A primeiro")

                    else:
                        try:
                            resultado = operacoes.transpor(matriz_a)
                            print(  "\n===== MATRIZ A TRANSPOSTA =====")
                            print(resultado)

                        except ValueError as erro:
                            print(f"\nErro: {erro}")
        except ValueError:
            print("\nEntrada inválida. Digite apenas números.")

    if __name__ == "__main__":
        main()
