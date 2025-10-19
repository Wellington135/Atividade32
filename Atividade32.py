# O sistema deve ler a média e a frequência do aluno.
#  Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário,
#  estará reprovado. Mostre a situação final.

print('Vamos analisar o seu estado escolar do ano letivo')
media=float(input('Digite a sua média: '))
frequencia= float(input('Digite a sua frequência: '))
if media >=7 and frequencia >= 0.75*100:
    print('Aprovado')
else:
    print('Reprovado')