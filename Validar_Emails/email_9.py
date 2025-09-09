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

# identificando email outros domínios

import re

email = input('Digite seu email: ').strip()

if re.search('^\w+@\w+\.(com|edu|gov|net|org|br)$', email):
    print('Email válido')
else:
    print('Email inválido')