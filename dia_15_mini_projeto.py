import sqlite3
import pandas as pd
import numpy as np

caminho_db = r"C:\Users\Desktop\OneDrive\Desktop\SQLite\empresa.db"
conexao = sqlite3.connect(caminho_db)
cursor = conexao.cursor()


df_join = pd.read_sql_query("""SELECT nome_funcionario, salario, nome_departamento 
                            FROM funcionarios
                            INNER JOIN departamentos
                            ON funcionarios.id_departamento = departamentos.id_departamento""",conexao)

# Criar nova coluna sem o agg
df_join["media_departamento"] = df_join.groupby("nome_departamento")["salario"].transform("mean")
df_join["status"] = np.where(
    
        df_join["salario"] > df_join["media_departamento"],
        "Acima da média",
        "Abaixo da média"
)



df_analises = df_join.groupby("nome_departamento").agg(
    media_salarios = ("salario","mean"),
    soma_salarios = ("salario","sum"),
    qtd_func = ("nome_funcionario","count")
  ).reset_index()


df_ordenado = df_analises.sort_values(by="soma_salarios", ascending=False)
df_filtro = df_analises[(df_analises["media_salarios"] > 5000) & (df_analises["qtd_func"] <= 2)]


df_analises["media_salarios"] = df_analises["media_salarios"].round(2)
df_join["media_departamento"] = df_join["media_departamento"].round(2)


relatorio_dept = df_ordenado[["nome_departamento", "qtd_func", "media_salarios", "soma_salarios"]]
relatorio_dept.to_csv("relatorio_departamentos.csv", index=False)

relatorio_func = df_join[["nome_funcionario", "nome_departamento", "salario", "media_departamento", "status"]]
relatorio_func = relatorio_func.sort_values(
    by=["nome_departamento", "salario"],
    ascending=[True, False]
)

relatorio_func.to_csv("relatorio_funcionarios.csv", index=False)









