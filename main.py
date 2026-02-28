from arquivos import *
from strings import *

# Programa Principal

menu1=['Registrar Gasto', 'Analisar Gastos', 'Sair do Programa']
tabela = 'contabilidade_pessoal.xlsx'
existe_criar(tabela)
df = pd.read_excel(tabela)
pd.options.display.float_format = '{:.2f}'.format

while True:
    cabecalho('Controle de Gastos Pessoal')
    for i, v in enumerate(menu1):
        print(f'{i+1} - {v}')
    linha()
    opc = leiaInt('Sua Opção: ')
    if opc == 1:
        df = opc1(df)
        df.to_excel(tabela, index = False)
        pausa()
    elif opc == 2:
        opc2(df)
        pausa()
    elif opc == 3:
        cabecalho('Saindo do Programa')
        break
    else:
        print('\033[31mEssa NÃO é uma das opções\033[m')
