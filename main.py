while True:
    print("TOOLKIT DE TERMINAL ---")
    print("1. Conversor de Moedas")
    print("2. Simulador de Posiçao de Lançamento")
    print("3. Sair do Sistema")

    opcao = input ("Escolha: ")

    if opcao == "1":
        print ("Bem vindo ao Conversor de Moedas!")
        quantia_brl = float(input("Digite o valor em BRL")) 
        preco_btc = float(input("Digite o preço de 1 BTC"))
        total_conversao = quantia_brl / preco_btc
        print(f"Você obtém um total de: {total_conversao} BTC")
    elif opcao == "2":
        print ("Utilize o Simulador de Posiçao de lançamento")
        capital = float(input ("Digite o capital inicial em R$: "))
        apy = float (input("Digite o APY (juros Anuais) em %"))
        dias = float (input("Figite a quantidade de dias: "))
        rendimento = capital * (apy / 100) * (dias / 365)
        total_final = capital + rendimento
        print (f"Depois de {dias} dias, seu saldo total será: R$ {total_final}")
        
    elif opcao == "3":
     print ("Saindo do programa. Até logo!")
     break
    else:
        print ("Opçao inválida! tente novamente.")
    