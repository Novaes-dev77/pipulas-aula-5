def ehprimo(n):
    if n < 2:
        return False
    
    for i in range(2,n):
        if n % 1 == 0:
            return False
        
    return True

valor = int(input('n=  '))
if ehprimo(valor):
    print('é primo')
else:
    print('não é primo')