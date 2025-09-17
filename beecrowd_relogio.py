c=int(input("Digite um Numero: "))
for i in range(0,c):
    h,m=map(int,input("Valor de Hora e Minutos: ").split())
    if 0 <= h < 360 and 0 <= m < 360:
        hora=h//30
        minuto=m//6
        print(f"{hora:02d}:{minuto:02d}")

while True:
    try:
        h, m = map(int, input().split())
        hora = h // 30
        minuto = m // 6
        print(f"{hora:02d}:{minuto:02d}")
    except EOFError:
        break
