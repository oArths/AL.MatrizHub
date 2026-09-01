# Relatório — Al.matrizHub (Calculadora de Matrizes)

**Disciplina:** Algoritmos e Lógica de Programação
**Entrega:** repositório Git

## 1. Decisões de projeto

- **Estrutura do código em pacote (`matrizhub/`):** o código foi organizado em
  módulos com responsabilidades bem definidas — `matriz.py` (representação dos
  dados), `operacoes.py` (lógica matemática) e `cli.py` (interação com o
  usuário). Essa separação facilita a leitura, a manutenção e a reutilização da
  lógica de matrizes fora do menu interativo.
- **Imutabilidade dos dados:** a matriz é armazenada como tupla de tuplas.
  Assim, as operações devolvem sempre uma nova instância de `Matriz`, e nunca
  alteram as matrizes originais — evitando efeitos colaterais inesperados.
- **Validação de entrada:** a classe `Matriz` valida no construtor se há linhas
  vazias ou linhas com tamanhos diferentes; as operações validam a
  compatibilidade das dimensões antes de calcular (ex.: na multiplicação, o
  número de colunas de A deve igualar o número de linhas de B).
- **Tratamento de erros na interface:** a CLI captura `ValueError` para
  entradas não numéricas e para erros de validação, exibindo mensagens
  amigáveis ao usuário em vez de interromper a execução.
- **Executável via PyInstaller:** o arquivo `main.spec` documenta a geração de
  um executável para quem não tem o Python instalado.

## 2. Funcionalidades implementadas

- Cadastro e exibição de duas matrizes (A e B).
- Soma (A + B) e subtração (A − B) de matrizes de mesma dimensão.
- Multiplicação de matrizes (A × B).
- **Opcional:** multiplicação da matriz A por um escalar.
- **Opcional:** transposição da matriz A.

## 3. Dificuldades encontradas

- **Manter as dimensões corretas na multiplicação:** foi o ponto de maior
  atenção para não confundir os índices `i`, `j` e `k`. A solução foi percorrer
  cada célula do resultado e somar o produto `A[i][k] * B[k][j]`.
- **Validação das dimensões:** garantir que todas as linhas tivessem o mesmo
  número de colunas exigiu checar os dados já na criação da matriz, para que
  nenhuma operação posterior trabalhasse com matrizes inválidas.
- **Robustez da entrada do usuário:** entradas não numéricas causavam a
  interrupção do programa; o tratamento de `ValueError` resolveu o problema.

## 4. Como executar e compilar

Instruções completas em [README.md](README.md). Resumo:

```bash
python main.py                  # executar
pip install pyinstaller && pyinstaller main.spec   # gerar o executável em dist/
```