# utilizando a biblioteca re
# validando um email
# utilizando a biblioteca re
# procurando o simbolo '@'

import re

email = input('Digite seu email: ').strip()

if re.search('@', email):
    print('Email válido')
else:
    print('Email inválido')