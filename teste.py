a = int(input("Verificador de números múltiplos, digite um número: "))
b = int(input("Digite outro número: "))

# Imprime os valores de a e b para depuração
print(f"Valor de a: {a}, Valor de b: {b}")

# Verifica se b é zero para evitar divisão por zero
if b == 0:
    print("Erro: Não é possível dividir por zero.")
elif a % b == 0:
    print("São Múltiplos")
else:
    print("Não São Múltiplos")
