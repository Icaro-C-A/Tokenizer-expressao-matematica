while True:
    try:
        string = str(input("Insira apenas caracteres válidos: "))
        #Deve aceitar apenas '+', '*', '-', '(', ')', espaços em brancos e numeros inteiros
    except:
        print ('Ocorreu um erro ao ler a string.')
    else:
        ok = True    
        for i in range (len(string)):
            if string [i] not in ['(', ')', '+', '-', '*', ' '] and not string[i].isdigit():
                print (f'\"{string}\" é uma string inválida. Tente novamente.')
                ok = False
                break
        if ok:
            break

categorias = {'pontuacao': ['(', ')'], 'operacoes': ['+', '-', '*']}
tokens = []

cont = 0
while cont < len(string):
    if string[cont] in categorias['operacoes'] or string[cont] in categorias['pontuacao']:
        tokens.append(string[cont])

    if string[cont].isdigit():
        token = ''
        while True:
            if cont < len(string) and string[cont].isdigit():
                token += string[cont]
                cont += 1                              
            else:
                break      
        tokens.append(token)

    cont += 1


print (tokens)