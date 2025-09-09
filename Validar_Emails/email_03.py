# validando um email
# separando em dois campos: usuario e dominio
# remove espaços em branco no início e no final do email

email = input('Digite seu email: ').strip()

usuario, dominio = email.split('@')

if usuario and dominio:
    print(f'Email válido. Usuário: {usuario} Domínio: {dominio}')
else:
    print('Email inválido')