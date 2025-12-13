import pandas as pd
import matplotlib.pyplot as plt
"""
Este projeto tem como objetivo realizar o cálculo dos impostos mensais e trimestrais ok
a partir do faturamento mensal de uma empresa. Para isso, o código aplica técnicas
fundamentais de análise de dados, incluindo:

- limpeza e transformação de dados financeiros (conversão de valores monetários para float);
- criação de funções para padronizar regras de cálculo tributário;
- iteração estruturada sobre um dicionário contendo o faturamento bruto por mês;
- construção de um DataFrame(Estrutura bidimensional semelhante a uma planilha ou tabela de banco) com Pandas para organização tabular das informações;
- geração de visualizações utilizando Matplotlib para análise gráfica do comportamento
  do faturamento.

O projeto integra conceitos essenciais de pré-processamento, cálculo programático e 
visualização de dados, reproduzindo de forma simples um fluxo típico utilizado em
análise financeira e tomada de decisão baseada em dados.
"""

faturamento = {
    'jan': 'R$ 95.141,98',
    'fev': 'R$ 95.425,16',
    'mar': 'R$ 89.716,31',
    'abr': 'R$ 78.459,99',
    'mai': 'R$ 71.087,28',
    'jun': 'R$ 83.911,06',
    'jul': 'R$ 56.467,26',
    'ago': 'R$ 88.513,58',
    'set': 'R$ 66.552,49',
    'out': 'R$ 80.164,07',
    'nov': 'R$ 66.964,33',
    'dez': 'R$ 71.525,25',
}

def transformar(val):
    val = val.replace("R$ ", "").replace(".", "").replace(",", ".")
    return float(val)

def calcular_imposto_mensal(valor):
    iss = valor * 0.05
    pis = valor * 0.0065
    cofins = valor * 0.03
    return iss + pis + cofins

def calcular_imposto_trimestral(valor):
    ir = valor * 0.048
    csll = valor * 0.0288
    ir_adicional = (valor - 20000) * 0.10 if valor > 20000 else 0
    return ir + csll + ir_adicional

for mes in faturamento:
    valor = transformar(faturamento[mes])
    imposto_mensal = calcular_imposto_mensal(valor)
    imposto_trimestral = calcular_imposto_trimestral(valor)

    faturamento[mes] = {
        'mes': mes,
        'valor': valor,
        'imposto_mensal': imposto_mensal,
        'imposto_trimestral': imposto_trimestral
    }

print(faturamento[mes])
#Tabela#
df = pd.DataFrame.from_dict(faturamento, orient='index')
print(df)

#Grafico
plt.figure(figsize=(10, 5))
#Cria uma nova área (janela)
plt.plot(df.index, df['valor'])
# df.index: é o eixo X (os meses: Jan, Fev, Mar, ...)
# df["Valor"]: é o eixo y (O faturamento dos meses)

#plt.bar(df.index, df["valor"])

plt.title("Faturamento Mensal")
# Coloca um titulo em cima do grafico
plt.xlabel("Mês")
# Coloca o titulo no eixo x, no caso aqui mês
plt.ylabel('Faturamento R$ ')
#Coloca um titulo no eixo y, no caso aqui Faturamento R$
plt.grid(True)
# Liga linhas tracejadas no fundo do grafico
plt.tight_layout()
#Ajusta automaticamente o espaçamento do gráfico:
plt.show()
#Essa é a função que finaliza e exibe o gráfico.