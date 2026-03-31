def validarsenha(senha):
    if len(senha) < 8:
        return 'senha invalida, muito curta.'
    
    temNumero = False
    teamMaiuscula = False

    for c in senha:
        if c == ' ':
            return 'senha invalida, não pode ter espaços.'

        if c >= '0' and c <= '9':
            temNumero = True

        if c >= "A" and c <= "Z":
                teamMaiuscula = True

    if not temNumero:
        return 'senha invalida, não tem numero'

    if not teamMaiuscula: 
        return 'senha invalida, não tem maiscula'
        
    return 'senha valida'


#maib
senha = input('digite a sua senha:')
print(validarsenha(senha))