# validando um email
# deve conter os simbolos '@' e '.'
# remove espaços em branco no início e no final do email

email = input('Digite seu email: ').strip()

if '@' in email and '.' in email:
    print('Email válido')
else:
    print('Email inválido')

