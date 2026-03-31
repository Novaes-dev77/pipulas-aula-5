def menu():
    while True:
        op = int(input('MENU\n1 - soma \n2 - média \n3 - sair \ndigite: '))
        if op == 3:
            break
        n1 = float(input('n1: '))
        n2 = float(input('n2: '))
        if op == 1:
            print(f'soma {n1} + {n2} = {n1+n2}')
        elif op == 2:
            print(f'media de {n1} e {n2} = {(n1+n2)/2}')
        else:
            print('opção errada')

menu()
