# https://drive.google.com/file/d/1g4A0DkMdGxwv9JSGO32DYqvPby45pIHG/view 

import pandas as pd


# ler o arquivo
dados_financeiros = pd.read_csv('pyFinanceiro\dados_financeiros.csv')
# print(dados_financeiros.head())

# calcular o número de meses únicos
meses_unicos = dados_financeiros['Data'].unique()
num_meses_unicos = len(meses_unicos)

# calcular o valor total líquido durante o período
valor_total_liquido = dados_financeiros['Lucros/Perdas'].sum()

# média dos lucros/perdas
media_lucros_perdas = dados_financeiros['Lucros/Perdas'].mean()

# a média das mudanças nos lucros/perdas durante todo o período
variacoes = dados_financeiros['Lucros/Perdas'].diff()
media_variacoes = variacoes.mean()


# identificar o maior aumento nos lucros/perdas (data e valor)
maior_aumento = variacoes.max()
mes_maior_aumento = dados_financeiros.loc[variacoes.idxmax(), 'Data']

# identificar o menor aumento nos lucros/perdas (data e valor)
menor_aumento = variacoes.min()
mes_menor_aumento = dados_financeiros.loc[variacoes.idxmin(), 'Data']

print(f'''
Análise Financeira
----------------------------
Total de meses: {num_meses_unicos}
total: ${valor_total_liquido:,.2f}
Média: ${media_lucros_perdas:,.2f}
Variação média: ${media_variacoes:,.2f}
Maior aumento nos lucros: {mes_maior_aumento} (${maior_aumento:,.2f})
Maior diminuição nos lucros: {mes_menor_aumento} (${menor_aumento:,.2f})
''')

with open('relatorio_financeiro.txt', 'w', encoding='utf-8') as relatorio:
    relatorio.write(f'''Análise Financeira
----------------------------
Total de meses: {num_meses_unicos}
total: ${valor_total_liquido:,.2f}
Média: ${media_lucros_perdas:,.2f}
Variação média: ${media_variacoes:,.2f}
Maior aumento nos lucros: {mes_maior_aumento} (${maior_aumento:,.2f})
Maior diminuição nos lucros: {mes_menor_aumento} (${menor_aumento:,.2f})''')