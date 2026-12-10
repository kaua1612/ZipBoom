'''
Questão 3 – Menu de controle de produção
Uma indústria deseja disponibilizar um menu para que os operadores possam acessar diferentes funcionalidades 
de um sistema de controle de produção.
Desenvolva um programa que apresente continuamente as seguintes opções:
Registrar produção. Consultar informações.
Exibir orientações de operação. Encerrar o programa.
O sistema deverá funcionar conforme as seguintes regras:
Ao selecionar a opção 1, apresentar a mensagem "Funcionalidade de registro de produção selecionada". Ao 
selecionar a opção 2, apresentar a mensagem "Funcionalidade de consulta selecionada".
Ao selecionar a opção 3, apresentar a mensagem "Orientações: registre corretamente os dados de produção". Ao 
selecionar a opção 4, apresentar a mensagem "Sistema encerrado" e finalizar a execução.
Caso o operador informe uma opção inexistente, apresentar a mensagem "Opção inválida".
Após executar qualquer opção diferente de encerramento, o menu deverá ser apresentado novamente.
'''

while True:
    print ("----------MENU DE OPERAÇÕES----------")
    print ("1 - Registrar produção")
    print ("2 - Consultar informações")
    print ("3 - Exibir orientações de operação")
    print ("4 - Encerrar programa")

    decision = int(input("Escolha uma das operações: "))
    if decision == 4:
        print ("Sistema encerrado.")
        break
    elif decision == 1:
        print ("Funcionalidade de registro de produção selecionada.")
    elif decision == 2: 
        print  ("Funcionalidade de consulta selecionada.")
    elif decision == 3:
        print ("Orientações: registre corretamente os dados de produção.")
    else:
        print ("Opção inválida.")
    