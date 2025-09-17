def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for i in range(2, n + 1):
            a, b = b, a + b
        return b
t = int(input())
for _ in range(t):
    n = int(input())
    resultado = fibonacci(n)
    print(f"Fib({n}) = {resultado}")
