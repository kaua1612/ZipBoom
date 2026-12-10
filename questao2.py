'''
Questão 2 – Registro de produção diária
Uma fábrica deseja acompanhar a quantidade de peças produzidas durante um turno de trabalho. Para isso, será 
desenvolvido um programa que registre a produção realizada em cada uma das 8 horas do turno.
Desenvolva um programa que solicite ao operador a quantidade de peças produzidas em cada hora. Após o registro 
das oito informações, o sistema deverá apresentar:
a) A quantidade total de peças produzidas durante o turno. - 
b) A média de produção por hora. - 
c) A quantidade de horas em que a produção foi superior a 50 peças.
d) A quantidade de horas em que a produção foi inferior a 30 peças.
e) A maior quantidade de peças produzidas em uma hora.
'''

producaoTotal = 0
mediaProducao = 0.0
producao50 = 0
producao30 = 0
maiorQtdPecas = 0
for i in range (8):
    producao = int(input(f"Digite a produção realizada na {1+i}º hora: "))
    producaoTotal += producao
    mediaProducao = producaoTotal/8
    if producao > 50:
        producao50 += 1
    if producao < 30:
        producao30 += 1
    if maiorQtdPecas < producao:
        maiorQtdPecas = producao

print ("----------RESUMO DA PRODUÇÃO----------")
print (f"A produção total de peças produzidas foi de {producaoTotal} peças.")
print (f"A média de produção foi de {mediaProducao} peças por hora.")
print (f"A produção foi superior a 50 peças durante {producao50} horas.")
print (f"A produção foi inferior a 30 peças durante {producao30} horas.")
print (f"A maior quantidade de peças produzidas em uma hora foi de {maiorQtdPecas}.")
print ("--------------------------------------")