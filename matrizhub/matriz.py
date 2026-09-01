"""Módulo que define a classe Matriz, responsável por representar uma matriz.

Uma matriz é armazenada como uma tupla de tuplas (imutável por segurança),
o que garante que os dados originais não sejam alterados por engano nas
operações que trabalham com cópias.
"""


class Matriz:
    """Representa uma matriz e fornece operações básicas de consulta.

    Atributos:
        dados (tuple): tupla de tuplas contendo os valores da matriz.
        linhas (int): quantidade de linhas da matriz.
        colunas (int): quantidade de colunas da matriz.
    """

    def __init__(self, *dados):
        """Cria uma matriz a partir das linhas informadas.

        Cada argumento posicional corresponde a uma linha da matriz.
        Exemplo: Matriz([1, 2], [3, 4]) cria uma matriz 2x2.

        Args:
            *dados: as linhas da matriz (cada uma uma sequência de valores).

        Raises:
            ValueError: se a matriz estiver vazia, possuir linha vazia ou
                linhas com tamanhos diferentes.
        """
        # A matriz não pode estar vazia.
        if not dados:
            raise ValueError("A matriz não pode estar vazia.")

        # O número de colunas é definido pelo tamanho da primeira linha.
        colunas = len(dados[0])

        # Nenhuma linha pode estar vazia.
        if colunas == 0:
            raise ValueError("A matriz não pode possuir linhas vazias.")

        # Todas as linhas devem ter o mesmo número de colunas.
        if any(len(linha) != colunas for linha in dados):
            raise ValueError("Todas as linhas devem possuir o mesmo número de colunas.")

        # Armazena os dados e as dimensões da matriz.
        self.dados = dados
        self.linhas = len(dados)
        self.colunas = colunas

    def linha(self, indice):
        """Retorna uma cópia da linha no índice informado (base 0)."""
        return list(self.dados[indice])

    def coluna(self, indice):
        """Retorna uma lista com os valores da coluna no índice informado (base 0)."""
        return [linha[indice] for linha in self.dados]

    def __str__(self):
        """Define como a matriz é exibida: uma linha por linha."""
        return "\n".join(str(linha) for linha in self.dados)