# validando um email
# separando em dois campos: usuario e dominio
# testando o usuario e o dominio

email = input('Digite seu email: ').strip()

usuario, dominio = email.split('@')

if usuario and '.' in dominio:
    print(f'Email válido. Usuário: {usuario} Domínio: {dominio}')
else:
    print('Email inválido')