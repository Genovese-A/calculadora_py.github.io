"""
Calculadora Com While
"""
while True:
    num_1 = input('Digite um numero: ')
    num_2 = input('Digite outro numero: ')
    operador = input('Digite um operador ( + - / *): ')

    num_validos = None
    num_1_float = 0
    num_2_float = 0

    try:
        num_1_float = float(num_1)
        num_2_float = float(num_2)
        num_validos = True
    except:
        num_validos = None

    if num_validos is None:
        print('Um ou ambos os números digitados são INVALIDOS')
        continue

    operador_validos = ' + - / *'

    if operador not in operador_validos:
        print('Operadores INVALIDOS')
        continue

    if len(operador) > 1:
        print('Digite apenas um operador')
        continue
    print("Realizando sua conta. Confira o resultado abaixo:")

    if operador == '+':
        print(f'{num_1_float} + {num_2_float} = ', num_1_float + num_2_float)
    elif operador == '-':
        print(f'{num_1_float} - {num_2_float} = ', num_1_float - num_2_float)
    elif operador == '/':
       print(f'{num_1_float} / {num_2_float} = ', num_1_float / num_2_float)
    elif operador == '*':
        print(f'{num_1_float} * {num_2_float} = ', num_1_float * num_2_float)
    else: 
        print('Nunca deveria chegar aqui.')
    

    sair = input('Quer sair? [s]im: ').lower().startswith('s')
    
    if sair is True:
        break