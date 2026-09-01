# Al.matrizHub — Calculadora de Matrizes

Aplicação de **linha de comando** em Python que representa matrizes e realiza
operações entre elas: **soma**, **subtração**, **multiplicação**,
**multiplicação por escalar** e **transposição**.

Trabalho da disciplina de Algoritmos e Lógica de Programação.

---

## Estrutura do repositório

```
AL.MatrizHub/
├── main.py               # ponto de entrada (executa o menu)
├── main.spec             # spec do PyInstaller (geração do .exe)
├── matrizhub/            # pacote com o código-fonte organizado
│   ├── __init__.py       # exporta as classes públicas e o main
│   ├── __main__.py       # permite executar com python -m matrizhub
│   ├── matriz.py         # classe Matriz (representação e validação)
│   ├── operacoes.py      # classe OperacoesMatriz (operações)
│   └── cli.py            # interface de linha de comando (menu)
├── pdf/                  # descrição da atividade (folhas do enunciado)
├── RELATORIO.md          # relatório do trabalho (decisões e dificuldades)
└── README.md             # este arquivo
```

## Pré-requisitos

- **Python 3.10 ou superior** (utilizado: 3.14).
- Nenhuma biblioteca externa é necessária para executar o programa
  (apenas a biblioteca padrão do Python).

## Como executar

É necessário estar com o **ambiente virtual (venv) ativado** e executar os
comandos a partir da raiz do projeto.

Ative o venv antes de rodar o programa:

```bash
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# Windows (cmd)
venv\Scripts\activate.bat

# Linux/macOS
source venv/bin/activate
```

Com o venv ativado:

```bash
# Opção 1 — via script principal
python main.py

# Opção 2 — via módulo do pacote
python -m matrizhub
```

No Windows, pode ser necessário usar `py` no lugar de `python`:

```bash
py main.py
```

Dentro do programa, siga o menu:

| Opção | Ação                          |
|-------|-------------------------------|
| 1     | Cadastrar a Matriz A          |
| 2     | Cadastrar a Matriz B          |
| 3     | Exibir a Matriz A             |
| 4     | Exibir a Matriz B             |
| 5     | Somar A + B                   |
| 6     | Subtrair A - B                |
| 7     | Multiplicar A x B             |
| 8     | Multiplicar a Matriz A por escalar |
| 9     | Transpor a Matriz A           |
| 0     | Sair                          |

## Como compilar (gerar o executável)

O executável é gerado com o **PyInstaller**. Com o venv ativado, instale-o
primeiro (você só precisa fazer isso uma vez):

```bash
pip install pyinstaller
```

Depois, ainda dentro do venv e na raiz do projeto, execute:

```bash
pyinstaller main.spec
```

O executável **`calculadora_matrizes.exe`** será gerado na pasta `dist/`.
Para rodá-lo: `dist\calculadora_matrizes.exe` (Windows) ou
`./dist/calculadora_matrizes` (Linux/macOS).

## Relatório

As decisões de projeto, dificuldades encontradas e itens opcionais
implementados estão descritos em [RELATORIO.md](RELATORIO.md).

## Entrega

Repositório Git — [definir link/URL do repositório, se aplicável], até a
data informada em sala de aula.