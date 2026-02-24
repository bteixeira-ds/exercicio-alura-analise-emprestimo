print("*** ANALISE DE EMPRESTIMO ***")

renda = float(input("Digite o valor da sua renda mensal: "))
parcela = float(input("Digite o valor da parcela desejada: "))

if renda > 2.000 and parcela <= 0.3 * renda:
    print("Emprestimo aprovado!")
elif renda <= 2.000:
    print("Reprovado")
else:
    print("Parcela acima de 30% da renda")