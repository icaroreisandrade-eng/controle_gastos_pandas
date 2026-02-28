import pandas as pd
from strings import cabecalho, leiaFloat, leiaInt, moeda, linha
from datetime import datetime

def existe_criar(arquivo):
    try:
        df = pd.read_excel(arquivo)
    except FileNotFoundError:
        df = pd.DataFrame(columns=['Categoria', 'Valor', 'Data'])
        df.to_excel(arquivo, index=False)

def opc1(df):
    cabecalho('Registrando Gastos')
    print('Exemplo: Alimentação, Contas, Mensalidades, Transporte, Casa, Lazer')
    categoria = str(input('Sua categoria: ')).strip().title()
    valor = leiaFloat('Valor: ')
    data = datetime.today().strftime('%m/%Y')
    dados_novo = {'Categoria': categoria, 'Valor': valor, 'Data': data}
    df = pd.concat([df, pd.DataFrame([dados_novo])], ignore_index=True)
    cabecalho('Gasto Registrado!')
    return df

def opc2(df):
    menu2 = ['Ver Tabela Completa', 'Gastos Totais', 'Gastos Mensais', 'Gastos por Categoria', 'Crescimento Mensal', 'Sair da análise']
    while True:
        cabecalho('Analisando Gastos')
        for i, v in enumerate(menu2):
            print(f'{i+1} - {v}')
        linha()
        analise = leiaInt('Sua Opção: ')
        linha()
        if analise == 1:
            cabecalho('Tabela Completa')
            print(df)
        elif analise == 2:
            cabecalho('Gastos Totais')
            gasto_tot = df['Valor'].sum()
            print(moeda(gasto_tot).center(50))
        elif analise == 3:
            cabecalho('Gastos Mensais')
            data_df = df.copy()
            data_df['Data']= pd.to_datetime(df['Data'], format='%m/%Y')
            gastos_mensais = data_df.groupby('Data')['Valor'].sum()
            for data, valor in gastos_mensais.items():
                print(f'{data.strftime("%m/%Y")} -> {moeda(valor)}')
        elif analise == 4:
            cabecalho('Gastos por Categoria')
            gastos_categoria = df.groupby('Categoria')['Valor'].sum()
            print(gastos_categoria.apply(moeda))
        elif analise == 5:
            cabecalho('Crescimento Mensal')
            df_temp = df.copy()
            df_temp['Data'] = pd.to_datetime(df_temp['Data'], format='%m/%Y')
            gastos_mensais = df_temp.groupby('Data')['Valor'].sum()
            gastos_mensais = gastos_mensais.sort_index()
            crescimento = gastos_mensais.pct_change() * 100
            relatorio = pd.DataFrame({'Total Gasto':gastos_mensais, 'Crescimento(%)': crescimento})
            relatorio = relatorio.round(2)
            print(relatorio)
        elif analise == 6:
            cabecalho('Saindo...')
            break
        else:
            print('\033[31mEssa NÃO é uma das opções\033[m')