# validando um email que deve conter o simbolo '@' e '.br'
# utilizando a biblioteca re
# ^: início da string
# $: fim da string
# . : qualquer caractere exceto nova linha
# * : 0 ou mais repetições
# +: 1 ou mais repetições
# ?: ou 1 repetição
# {m}: m  repetições
# {m, n}: m-n repetições


import re

email = input('Digite seu email: ').strip()

if re.search('.+@.+.br', email):
    print('Email válido')
else:
    print('Email inválido')
