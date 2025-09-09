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

# identificando email outros domínios e ignorando o case sensitive

import re

email = input('Digite seu email: ').strip()

# SOL #1
# email=input('Digite um email: ').strip().lower()

# SOL #2
# if re.search(r'^\w+@\w+\.(br|com|net|org)$', email.lower()):

#SOL #3
if re.search('^\w+@\w+\.br$', email, re.IGNORECASE):
    print('Email válido')
else:
    print('Email inválido')

