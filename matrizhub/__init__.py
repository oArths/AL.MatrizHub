"""Pacote Al.matrizHub — Calculadora de Matrizes.

Estrutura do pacote:
    matriz     : define a classe Matriz, que representa e valida uma matriz.
    operacoes  : define a classe OperacoesMatriz, com soma, subtração,
                 multiplicação, multiplicação por escalar e transposição.
    cli        : interface de linha de comando (menu interativo).
"""

from .cli import main
from .matriz import Matriz
from .operacoes import OperacoesMatriz

__all__ = ["Matriz", "OperacoesMatriz", "main"]
__version__ = "1.0.0"