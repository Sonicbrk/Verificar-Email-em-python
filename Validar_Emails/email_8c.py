# validando um email
# utilizando a biblioteca re
# . : qualquer caractere exceto nova linha
# * : 0 ou mais repetições
# +: 1 ou mais repetições
# ?: ou 1 repetição
# {m}: m  repetições
# {m, n}: m-n repetições
# ^: (Sinal de circunflexo.) Corresponde ao início da string.
# $: Corresponde ao final da string ou logo antes da nova linha no final da string.
# \w: Em expressões regulares, \w é um atalho que corresponde a qualquer caractere de palavra, ou seja:
#    Letras (maiúsculas e minúsculas): a-z, A-Z
#    Dígitos: 0-9
#    Caractere underscore (_)
# \w não permite caracteres como o ponto (.) ou hífen (-) no nome de usuário ou no nome de domínio, tornando essa expressão mais restritiva que padrões mais permissivos de validação de e-mails.

# identificando email '.br'

import re

email = input('Digite seu email: ').strip()

if re.search('^\w+@\w+\.br$', email):
    print('Email válido')
else:
    print('Email inválido')