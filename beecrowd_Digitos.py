c=int(input("Digite um numero: "))
for i in range(0,c):
    n1=int(input("Primeiro valor: "))
    n2=int(input("Segundo valor: "))
    ###n1, n2 = map(int, input("Digite dois valores separados por espaço: ").split())
    elevado_r=n1**n2
    tamanho=len(str(elevado_r))
    print(tamanho)