def linha(tam=50):
    print('-'*tam)

def cabecalho(txt, tam=50):
    linha()
    print(txt.center(tam))
    linha()

def leiaInt(txt):
    while True:
        try:
            a = int(input(txt))
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um valor válido!\033[m')
        except KeyboardInterrupt:
            print('\033[31mO usuário não digitou nada!\033[m')
        else:
            break
    return a

def leiaFloat(txt):
    while True:
        try:
            a = float(input(txt))
        except (ValueError, TypeError):
            print('\033[31mERRO! Digite um valor válido!\033[m')
        except KeyboardInterrupt:
            print('\033[31mO usuário não digitou nada!\033[m')
        else:
            break
    return a

def moeda(num=0, cifr='R$'):
    return f'{cifr}{num:.2f}'.replace('.', ',')

def pausa():
    input('Pressione ENTER para continuar.')