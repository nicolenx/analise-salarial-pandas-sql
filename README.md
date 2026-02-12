# Análise Salarial com Pandas e SQL

Mini projeto de análise de dados utilizando Python, SQL e Pandas.

## Objetivo

Realizar uma análise salarial por departamento, identificando:

- Média salarial por departamento
- Soma total de salários por departamento
- Quantidade de funcionários por setor
- Funcionários acima ou abaixo da média do seu departamento

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- SQLite
- SQL (INNER JOIN)

## Estrutura da análise

O projeto foi dividido em dois níveis:

### Nível Funcionário
- Cálculo da média salarial por departamento utilizando `groupby + transform`
- Criação de coluna indicando se o funcionário está acima ou abaixo da média

### Nível Departamento
- Agregações com `groupby + agg`
- Cálculo de média, soma e quantidade de funcionários
- Ordenação e filtros estratégicos
- Exportação de relatórios em CSV

## Relatórios

- `relatorio_departamentos.csv`
- `relatorio_funcionarios.csv`

---

