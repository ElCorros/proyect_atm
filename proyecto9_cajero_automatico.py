#Cajero Automatico

salir = False
saldo = 1000
while not salir:
    print('*** Cajero automatico ***')
    print('''Operaciones que puedes realizar:
        1. Consultar Saldo
        2. Retirar Dinero
        3. Depositar Dinero
        4. Salir''')
    eleccion = int(input('Escoja una opción: '))
    if eleccion == 1:
        print('--------------------------')
        print(f'Saldo de la cuenta: {saldo}')
        print('--------------------------\n')
    elif eleccion == 2:
        print('------------------------')
        retirada = int(input('Indique que cantidad de dinero desa retirar: '))
        if retirada <= saldo:
            saldo -= retirada
            print('Operación realizada con éxito')
        else:
            print('Error: No dispone de los suficientes fondos')
        print('------------------------\n')
    elif eleccion == 3:
        print('-----------------------------------------------------')
        ingreso = int(input('Indique que cantidad de dinero le gustaría ingresar: '))
        saldo += ingreso
        print('Operación realizada con éxito')
        print('-----------------------------------------------------\n')
    elif eleccion == 4:
        salir = True
        print('Saliendo...')
    else:
        print('''-------------------------------
Opcion inválida marque de nuevo
-------------------------------\n''')
print('Hasta Pronto!')
