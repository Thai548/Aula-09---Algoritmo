def dobro(x):
    return x * 2


def triplo(x):
    return x * 3

def quadrado(x):
    return x * x

def metade(x):
    return x / 2


n= int(input('Informe um número: '))

print('\n////// MENU DE OPÇÕES ///////\n[1] - Dobro\n[2] - Triplo\n[3] - Quadrado\n[4] - Metade')
opcao = int(input('Escolha uma opção: '))


match opcao:
    case 1:
        resposta = dobro(n)
    case 2:
        resposta = triplo(n)
    case 3:
        resposta = quadrado(n)
    case 4:
        resposta = metade(n)
    case _:
        print('Opção Inválida')

print(f'Resultado: {resposta}')
