def nova_prestacao():
    prestacao = float(input("Digite o valor da prestação atual: "))
    taxa = float(input("Digite a taxa de juros (% ao dia): "))
    dias = int(input("Digite o número de dias de atraso: "))
    nova = prestacao + (prestacao * taxa * dias / 100)
    print("Nova prestação =", nova)
nova_prestacao()