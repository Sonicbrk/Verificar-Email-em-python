# validando um email
# separando em dois campos: usuario e dominio
# testando se o dominio termina com 'unip.br' 

import re

email = input('Digite seu email: ').strip()

usuario, dominio = email.split('@')

if usuario and dominio.endswith('unip.br'):
    print(f'Email válido. Usuário: {usuario} Domínio: {dominio}')
else:
    print('Email inválido')