# validando um email
# deve conter o simbolo @

email = input('Digite seu email: ')

if '@' in email:
    print('Email válido')
else:
    print('Email inválido')