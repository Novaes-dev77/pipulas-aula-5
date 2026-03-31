def calcularNotas(valor):
    for nota in (100,50,20,10):
        qnt = valor // nota
        valor = valor % nota
        if qnt > 0:
            print(f'{qnt} notas de {nota}')

valor = int(input('digite um valor: '))
calcularNotas(valor)