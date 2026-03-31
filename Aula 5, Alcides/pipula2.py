def simularcrescimento(população, taxa, limite):
    anos = 0
    while população <= limite:
        população = população * (1 + taxa)
        anos +=1
    return anos

#main
p = float(input('população inicial: '))
t = float(input('taxa (%): '))
l = float(input('limite: '))

print(f'anos = {simularcrescimento(p, t, l)}')