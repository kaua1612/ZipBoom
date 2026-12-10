'''
Questão 4 – Análise de medições de temperatura
Uma equipe de manutenção precisa de um programa para armazenar e analisar as temperaturas registradas em 
diferentes momentos do funcionamento de uma máquina.
Desenvolva um programa que solicite ao operador 10 medições de temperatura e armazene todos os valores 
informados em um vetor.
Após o registro das medições, o programa deverá apresentar:
a) Todas as temperaturas registradas, respeitando a ordem de entrada. - 
b) A média das temperaturas.-
c) A maior temperatura registrada. -
d) A menor temperatura registrada. - 
e) A quantidade de medições que ficaram acima de 90 °C.
f) As posições do vetor em que foram registradas temperaturas acima de 90 °C.
'''

posicao = [ ]
tempsQtd90 = 0
temps = [ ]
for i in range (10):
    temp = float(input(f"Digite a medição de temperatura no {1+i}º momento: "))
    temps.append(temp)
mediaTemp = (sum(temps))/10
for i in range (len(temps)):
    if temps[i] > 90.0:
        print (temps[i])
        tempsQtd90 += 1
        posicao.append(i)

print (f"As temperaturas que foram registradas são {temps}.")
print (f"A média das temperaturas registradas é {mediaTemp}.")
print (f"A maior temperatura registrada foi {max(temps)}.")
print (f"A menor temperatura registrada foi {min(temps)}.")
print (f"Foram registradas {tempsQtd90} temperaturas acima de 90°C .")
print (f"E estão respectivamente nas seguintes posições: {posicao}.")