"""Módulo com a classe OperacoesMatriz, que realiza operações com matrizes.

As operações implementadas devolvem sempre uma nova instância de Matriz,
sem modificar as matrizes de entrada.
"""

from .matriz import Matriz


class OperacoesMatriz:
    """Realiza operações básicas entre matrizes (soma, subtração, produto
    e outras operações matemáticas úteis)."""

    def somar(self, matriz_a, matriz_b):
        """Soma a Matriz A com a Matriz B, elemento a elemento.

        Args:
            matriz_a (Matriz): primeira parcela.
            matriz_b (Matriz): segunda parcela.

        Returns:
            Matriz: resultado da soma.

        Raises:
            ValueError: se as matrizes não possuírem o mesmo tamanho.
        """
        # A soma exige que as dimensões das duas matrizes coincidam.
        if matriz_a.linhas != matriz_b.linhas or matriz_a.colunas != matriz_b.colunas:
            raise ValueError("As matrizes devem possuir o mesmo tamanho.")

        resultado = []

        # Percorre cada posição somando os elementos correspondentes.
        for i in range(matriz_a.linhas):
            linha = []

            for j in range(matriz_a.colunas):
                linha.append(matriz_a.dados[i][j] + matriz_b.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)

    def subtrair(self, matriz_a, matriz_b):
        """Subtrai a Matriz B da Matriz A, elemento a elemento (A - B).

        Args:
            matriz_a (Matriz): minuendo.
            matriz_b (Matriz): subtraendo.

        Returns:
            Matriz: resultado da subtração.

        Raises:
            ValueError: se as matrizes não possuírem o mesmo tamanho.
        """
        # A subtração exige que as dimensões das duas matrizes coincidam.
        if (
            matriz_a.linhas != matriz_b.linhas
            or matriz_a.colunas != matriz_b.colunas
        ):
            raise ValueError("As matrizes devem possuir o mesmo tamanho.")

        resultado = []

        # Percorre cada posição subtraindo os elementos correspondentes.
        for i in range(matriz_a.linhas):
            linha = []

            for j in range(matriz_a.colunas):
                linha.append(matriz_a.dados[i][j] - matriz_b.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)

    def multiplicar(self, matriz_a, matriz_b):
        """Multiplica a Matriz A pela Matriz B (A x B).

        A multiplicação de matrizes é possível quando o número de colunas
        de A é igual ao número de linhas de B.

        Args:
            matriz_a (Matriz): primeiro fator.
            matriz_b (Matriz): segundo fator.

        Returns:
            Matriz: resultado do produto.

        Raises:
            ValueError: se a quantidade de colunas de A diferir da
                quantidade de linhas de B.
        """
        # Regra de compatibilidade do produto de matrizes.
        if matriz_a.colunas != matriz_b.linhas:
            raise ValueError(
                "O número de colunas da Matriz A deve ser igual ao número de linhas da Matriz B."
            )

        resultado = []

        # Para cada célula (i, j) do resultado, soma os produtos
        # dos elementos da linha i de A pelos elementos da coluna j de B.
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
        """Multiplica cada elemento da matriz por um número (escalar).

        Args:
            matriz (Matriz): matriz a ser multiplicada.
            escalar (int, float): número pelo qual os elementos serão multiplicados.

        Returns:
            Matriz: matriz resultante da multiplicação pelo escalar.
        """
        resultado = []

        # Percorre todas as posições multiplicando pelo escalar.
        for i in range(matriz.linhas):
            linha = []

            for j in range(matriz.colunas):
                linha.append(matriz.dados[i][j] * escalar)

            resultado.append(linha)

        return Matriz(*resultado)

    def transpor(self, matriz):
        """Retorna a matriz transposta, trocando linhas por colunas.

        Na transposta, o elemento da posição (i, j) passa a ocupar a
        posição (j, i).

        Args:
            matriz (Matriz): matriz a ser transposta.

        Returns:
            Matriz: matriz transposta.
        """
        resultado = []

        # Para cada coluna da matriz original, gera uma nova linha.
        for j in range(matriz.colunas):
            linha = []

            for i in range(matriz.linhas):
                linha.append(matriz.dados[i][j])

            resultado.append(linha)

        return Matriz(*resultado)