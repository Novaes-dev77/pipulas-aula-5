def calcularResultado():
    n1 = float(input('nota 1: '))
    n2 = float(input('nota 2: '))
    n3 = float(input('nota 3: '))
    média = (n1+n2+n3)/3
    if média <6:
        rec = float(input('recuperação: '))
        média = (média+rec)/2

    return média

n = calcularResultado()
if n >= 6:
    print('aprovado')
else:
    print('reprovado')


