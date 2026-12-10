'''
Questão 1 – Controle de temperatura de máquinas
Uma indústria precisa de um programa para verificar se a temperatura de uma máquina está dentro dos limites 
recomendados para seu funcionamento.
O equipamento trabalha adequadamente quando sua temperatura está entre 60 °C e 90 °C. Valores fora desse 
intervalo exigem atenção da equipe de manutenção.
Desenvolva um programa que solicite ao operador a temperatura atual da máquina e apresente uma mensagem conforme 
as seguintes condições:
Temperatura inferior a 60 °C: apresentar a mensagem "Temperatura abaixo do limite operacional". Temperatura 
entre 60 °C e 90 °C, inclusive: apresentar a mensagem "Temperatura dentro dos parâmetros". Temperatura superior 
a 90 °C: apresentar a mensagem "ALERTA: Temperatura acima do limite operacional". O programa deverá apresentar 
a temperatura informada e a respectiva situação identificada.
'''

tempAtual = float(input("Digite a temperatura atual da máquina em graus: "))
if tempAtual < 60: 
    print (f"temperatura informada: {tempAtual}°C\nTemperatura abaixo do limite operacional.")
elif tempAtual >= 60 and tempAtual <= 90:
    print (f"temperatura informada: {tempAtual}°C\nTemperatura dentro dos parâmetros.")
else:
    print(f"temperatura informada: {tempAtual}°C\nALERTA: Temperatura acima do limite operacional.")