#Desenvolva um programa que solicite ao usuário dois números. Em seguida, o programa deve apresentar um menu com as opções de 
#operações matemáticas: soma, subtração, multiplicação e divisão. 
#O usuário deverá escolher uma das opções, e o programa deve executar a operação selecionada utilizando funções específicas para cada cálculo. 
#Ao final, o resultado da operação escolhida deve ser exibido na tela. 


def soma(a, b):
    return a + b


def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao( a, b):
    return a / b

a= float(input('Informe um número: '))
b= float(input('Informe um número: '))


print('\n////// MENU DE OPÇÕES ///////\n[1] - Soma\n[2] - Subtração\n[3] - Multiplicação\n[4] - Divisão')
opcao = int(input('Escolha uma opção: '))


match opcao:
    case 1:
        resposta = soma(a,b)
    case 2:
        resposta = subtracao(a,b)
    case 3:
        resposta = multiplicacao(a,b)
    case 4:
        resposta = divisao(a,b)
    case _:
        print('Opção Inválida')

print(f'Resultado: {resposta:.2f}')
