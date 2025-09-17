a,b,c=map(float,input("Digite os valores de a, b e c: ").split())

if a==0 or b==0 or c==0: 
    print("Impossível calcular")
else:
    delta=(b**2)-(4*a*c)
    if delta<0:
        print("Impossível calcular")
    else:
        x1=(-b+(delta**0.5))/(2*a)
        x2=(-b-(delta**0.5))/(2*a)
        print("x1 = %.5f\nx2 = %.5f" %(x1,x2))
