num_maior=0
posicao=0
for i in range(1, 101):
    num=int(input())
    if num > num_maior:
        num_maior=num
        posicao=i
print(num_maior)
print(posicao)
