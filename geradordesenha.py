#maiúsculas e minúsculas
#símbolos e espaços
#evitar qualquer informações biograficas

"""
Security = chave
Securtlty = senha

1 = 1
2 = 2
até 9 = 9
10 = A
11 = B
12 = C
13 = D
14 = E
15 = F

"""
#input() é uma função que permite que o programa receba dados fornecidos pelo usuário diretamente do terminal.

chave = input("Digite a base da sua senha:")

senha = ""
# verifica cada letra na chave
# podemos utilizar if e elif na mesma linha
for letra in chave:
    if letra in "Aa": senha = senha + "1"
    elif letra in "Bb": senha = senha + "@"
    elif letra in "Cc": senha = senha + "2"
    elif letra in "Dd": senha = senha + "3"
    elif letra in "Ee": senha = senha + "4"
    elif letra in "Ff": senha = senha + "5"
    elif letra in "Rr": senha = senha + "#"
    elif letra in "Ss": senha = senha + "%"
    elif letra in "Mm": senha = senha + "$"
    else: senha = senha + letra
#essas acima foram as substituições
print(senha)
