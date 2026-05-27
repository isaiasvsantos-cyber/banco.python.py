saldo = 1000.0

while True:
    print("\n=== SIMULAÇÃO DE CONTA BANCÁRIA ===")
    print("1 - Consultar saldo")
    print("2 - Sacar dinheiro")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"Seu saldo atual é: R${saldo:.2f}")
    elif opcao == "2":
        try:
            valor = float(input("Digite o valor do saque: R$ "))
        except ValueError:
            print("Valor inválido. Digite um número.")
            continue

        if valor <= 0:
            print("O valor do saque deve ser maior que zero.")
        elif valor > saldo:
            print("Saldo insuficiente para esse saque.")
        else:
            saldo -= valor
            print(f"Saque realizado com sucesso. Novo saldo: R${saldo:.2f}")
    elif opcao == "3":
        print("Encerrando o sistema. Obrigado por usar o banco.")
        break
    else:
        print("Opção inválida. Escolha 1, 2 ou 3.")
