while True:
    D, N = input().split()
    if D == '0' and N == '0':
        break
    
    # Remove todas as ocorrências do dígito D
    resultado = N.replace(D, '')
    
    # Se ficar vazio, significa que virou zero
    if resultado == '':
        resultado = '0'
    
    # Imprime como inteiro para tirar zeros à esquerda
    print(int(resultado))
