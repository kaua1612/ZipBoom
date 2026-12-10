'''
Questão 5 – Organização do sistema por funções
Uma empresa está reorganizando seus programas para facilitar a manutenção e o reaproveitamento dos códigos 
desenvolvidos. Para isso, solicitou a criação de um programa que realize operações matemáticas utilizadas em 
relatórios de produção.
Desenvolva um programa que apresente um menu com as seguintes opções:
Calcular a média de produção. Identificar a maior produção. Identificar a menor produção. Encerrar o programa.
O programa deverá solicitar ao usuário cinco valores de produção e armazená-los em um vetor. Cada operação 
deverá ser implementada em uma função específica:
A função de média deverá receber os valores registrados e retornar a média. A função de maior produção deverá 
identificar e retornar o maior valor.
A função de menor produção deverá identificar e retornar o menor valor.
O menu deverá permanecer disponível até que o usuário escolha a opção de encerramento.
Ao selecionar uma operação, o sistema deverá executar a respectiva função e apresentar o resultado 
correspondente. Caso seja informada uma opção inexistente, deverá apresentar uma mensagem de erro.
'''

#defs
def media ():
    mediaProducao = (sum(totalProducao))/5
    print (f"A média da produção foi de {mediaProducao} peças.")

def maior ():
    maiorValor = max(totalProducao)
    print(f"A maior produção registrada foi de {maiorValor} peças.")

def menor ():
    menorValor = min(totalProducao)
    print (f"A menor produção registrada foi de {menorValor} peças.")

totalProducao = [ ]
print ("----------SOLICITAÇÃO DE PRODUÇÃO----------")
for i in range (5):
    valores = int(input("Digite o valor das produções: "))
    totalProducao.append(valores)

while True:
    print ("----------MENU DE OPERAÇÕES----------")
    print ("1 - Calcular a média de produção.")
    print ("2 - Identificar a maior produção.")
    print ("3 - Identificar a menor produção.")
    print ("4 - Encerrar o programa")
    decision = int(input("Escolha uma operação: "))

    if decision == 1:
        media ()
    elif decision == 2:
        maior ()
    elif decision == 3:
        menor ()
    elif decision == 4:
        print ("Programa encerrado.")
        break
    else:
        print ("ERRO\nCódigo Inválido!")