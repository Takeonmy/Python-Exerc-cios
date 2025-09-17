contador_tempo=0
c=int(input("Numero De Teste: "))

for i in range(0,c):
    palavra=input("Digite a palavra: ")
    tamanho=len(palavra)
    contador_tempo=tamanho*0.01
    print(f"{contador_tempo:.3f}")



