print("BEM VINDO AVENTUREIRO")
input("Pressione Enter para continuar...")
print("Você está em uma floresta escura e misteriosa")
print("Você está perdido e não sabe como sair")
print("Você tem duas opções:")
print("1 - Seguir em frente")
print("2 - Voltar para trás")
opcao = int(input("Qual é a sua escolha? "))
if opcao == 1:
    print("Você encontrou um rio")
    print("Você tem duas opções:")
    print("1 - Seguir o rio")
    print("2 - Cruzar o rio")
    opcao = int(input("Qual é a sua escolha? "))
    if opcao == 1:
        print("Você encontrou um barco")
        print("Você tem duas opções:")
        print("1 - Pegar o barco")
        print("2 - Seguir o rio a pé")
        opcao = int(input("Qual é a sua escolha? "))
        if opcao == 1:
            print("Você pegou o barco e conseguiu sair da floresta")
        else:
            print("Você seguiu o rio a pé e se perdeu ainda mais")
else:
    print("Você voltou para trás e se perdeu ainda mais")
    if opcao == 2:
        print("Você encontrou um lobo")
        print("Você tem duas opções:")
        print("1 - Correr")
        print("2 - Ficar parado")
        opcao = int(input("Qual é a sua escolha? "))
        if opcao == 1:
            print("Você correu e conseguiu sair da floresta")
        else:
            print("Você ficou parado e o lobo te atacou")
            print("Você morreu")