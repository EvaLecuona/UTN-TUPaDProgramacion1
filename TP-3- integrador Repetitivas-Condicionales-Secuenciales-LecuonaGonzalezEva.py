#Ejercicio 1#

nombre = input("Ingresa el nombre del cliente ")
while not nombre.isalpha():
    print("Ocurrio un error: El nombre debe contener solo letras y no estar vacio")
    nombre = input("Ingresa el nombre del cliente ")

cantidad_string = input("Cantidad de productos a comprar: ")
while not (cantidad_string.isdigit() and int(cantidad_string) > 0):
    print("Ocurrio un error: La cantidad de productos debe ser mayor a 0")
    cantidad_string = input("Cantidad de productos a comprar: ")

cantidad = int(cantidad_string)

total_sin_desc = 0
total_con_desc = 0

for i in range(1, cantidad + 1):
    precio_string = input(f"Producto {i} - Precio: ")
    while not precio_string.isdigit():
        print("Ocurrio un error: el precio debe ser un numero entero")
        precio_string = input(f"Producto {i} - Precio: ")
    
    precio = int(precio_string)
    
    tiene_desc = input("Tiene descuento el producto? (Marcar S/N): ").lower()
    while tiene_desc not in ['s', 'n']:
        print("Ocurrio un error: Ingrese 'S' para Si o 'N' para No")
        tiene_desc = input("Tiene descuento el producto? (Marcar S/N): ").lower()

    total_sin_desc += precio
    
    if tiene_desc == 's':
        precio_final = precio * 0.90
    else:
        precio_final = precio
        
    total_con_desc += precio_final

ahorro = total_sin_desc - total_con_desc
promedio = total_con_desc / cantidad

print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_desc}")
print(f"Total con descuentos: ${total_con_desc:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")


#Ejercicio 2#

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 1
acceso_concedido = False

while intentos <= 3:
    print(f"Intento {intentos}/3")
    usuario_ingresado = input("Usuario: ")
    clave_ingresada = input("Clave: ")

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print("Acceso concedido!")
        acceso_concedido = True
        break
    else:
        print("Ocurrio un error: las credenciales son invalidas.")
        intentos += 1

if not acceso_concedido:
    print("Cuenta bloqueada")

while acceso_concedido:
    print("\n--- Menu del Campus ---")
    print("1- Ver estado de inscripcion")
    print("2- Cambiar clave")
    print("3- Mostrar mensaje motivacional")
    print("4- Salir")
    
    opcion = input("Opcion: ")

    if not opcion.isdigit():
        print("Ocurrio un error: ingrese un numero valido")
        continue

    if opcion == "1":
        print("Estado: Inscripto")
    
    elif opcion == "2":
        nueva_clave = input("Nueva clave (el minimo es de 6 caracteres): ")
        
        if len(nueva_clave) < 6:
            print("Ocurrio un error: el minimo es de 6 caracteres")
        else:
            confirmacion = input("Confirme su nueva clave: ")
            if nueva_clave == confirmacion:
                clave_correcta = nueva_clave
                print("Clave cambiada con exito")
            else:
                print("Ocurrio un error: las claves no coinciden")
                
    elif opcion == "3":
        print("Mensaje motivacional: El que madruga, Dios lo ayuda")
        
    elif opcion == "4":
        print("Saliendo del sistema...")
        acceso_concedido = False
        
    else:
        print("Ocurrio un error: La opcion no existe")


#Ejercicio 3#

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Nombre del operador: ")
while not operador.isalpha():
    operador = input("Ocurrio un error: Solo se puede ingresar letras ")

continuar = True

while continuar:
    print(f"\n--- Agenda de {operador} ---")
    print("1- Reservar turno")
    print("2- Cancelar turno")
    print("3- Ver agenda del dia")
    print("4- Ver resumen general")
    print("5- Cerrar sistema")
    
    opcion = input("Elegi una opcion")

    if opcion == "1":
        dia = input("Dia (1=Lunes , 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Ocurrio un error:Solo se permiten letras")
            
            
            if dia == "1":
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("Error: El paciente ya tiene un turno ese dia")
                elif lunes1 == "": 
                    lunes1 = paciente
                elif lunes2 == "": 
                    lunes2 = paciente
                elif lunes3 == "": 
                    lunes3 = paciente
                elif lunes4 == "": 
                    lunes4 = paciente
                else: print("El dia lunes esta lleno")

            else:
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("Error: El paciente ya tiene un turno ese dia")
                elif martes1 == "": 
                    martes1 = paciente
                elif martes2 == "": 
                    martes2 = paciente
                elif martes3 == "": 
                    martes3 = paciente
                else: print("El dia martes esta lleno")
        else:
            print("Dia invalido")

    elif opcion == "2":
        dia = input("Dia (1=Lunes , 2=Martes): ")
        paciente = input("Nombre a cancelar: ")
        if dia == "1":
            if lunes1 == paciente: 
                lunes1 = ""
            elif lunes2 == paciente: 
                lunes2 = ""
            elif lunes3 == paciente: 
                lunes3 = ""
            elif lunes4 == paciente: 
                lunes4 = ""
            else: print("Paciente no encontrado")
        elif dia == "2":
            if martes1 == paciente: 
                martes1 = ""
            elif martes2 == paciente: 
                martes2 = ""
            elif martes3 == paciente: 
                martes3 = ""
            else: print("Paciente no encontrado")

    elif opcion == "3":
        dia = input("Ver agenda: (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"1. {lunes1 if lunes1 != '' else 'libre'}")
            print(f"2. {lunes2 if lunes2 != '' else 'libre'}")
            print(f"3. {lunes3 if lunes3 != '' else 'libre'}")
            print(f"4. {lunes4 if lunes4 != '' else 'libre'}")
        elif dia == "2":
            print(f"1. {martes1 if martes1 != '' else 'libre'}")
            print(f"2. {martes2 if martes2 != '' else 'libre'}")
            print(f"3. {martes3 if martes3 != '' else 'libre'}")

    elif opcion == "4":
        ocupados_lunes = 0
        if lunes1 != "": 
            ocupados_lunes += 1
        if lunes2 != "": 
            ocupados_lunes += 1
        if lunes3 != "": 
            ocupados_lunes += 1
        if lunes4 != "": 
            ocupados_lunes += 1
        
        ocupados_martes = 0
        if martes1 != "": 
            ocupados_martes += 1
        if martes2 != "": 
            ocupados_martes += 1
        if martes3 != "": 
            ocupados_martes += 1
        
        print(f"Lunes: {ocupados_lunes} ocupados, {4 - ocupados_lunes} libres")
        print(f"Martes: {ocupados_martes} ocupados, {3 - ocupados_martes} libres")
        
        if ocupados_lunes > ocupados_martes: 
            print("Dia con mas turnos ocupados: Lunes")
        elif ocupados_martes > ocupados_lunes: 
            print("Dia con mas turnos ocupados: Martes")
        else: 
            print("Hay empate en cantidad de turnos")

    elif opcion == "5":
        print("Cerrando sistema...")
        continuar = False
    else:
        print("La opcion no es valida")



#Ejercicio 4#

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
veces_seguidas_forzar = 0 

agente = input("Nombre del Agente: ")
while not agente.isalpha():
    agente = input("Ocurrio un error: Ingrese solo letras para el nombre: ")

print(f"\nBienvenido Agente {agente}! La boveda tiene 3 cerraduras.Suerte!")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma == True and tiempo <= 3:
        print("SISTEMA BLOQUEADO POR ALARMA. El tiempo es insuficiente para desactivarla")
        break

    print(f"ESTADO: Energia: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    if alarma:
        print("ALARMA ACTIVADA")
    
    print("\nAcciones:")
    print("1- Forzar cerradura (-20 energia, -2 tiempo)")
    print("2- Hackear panel (-10 energia, -3 tiempo)")
    print("3- Descansar (+15 energia, -1 tiempo)")
    
    opcion = input("Elegi una accion:")
    while not opcion.isdigit():
        opcion = input("Error.Ingresa un numero (1 a 3)")

    if opcion == "1":
        veces_seguidas_forzar += 1
        energia -= 20
        tiempo -= 2
        if veces_seguidas_forzar == 3:
            print("LA CERRADURA SE TRABO. La forzaste demasiadas veces")
            alarma = True
        else:
            if energia < 40:
                print("RIESGO DE ALARMA.La energia es baja")
                num = input("Elegi un numero de seguridad (1 a 3)")
                while not num.isdigit() or int(num) < 1 or int(num) > 3:
                    num = input("Error.Elegi 1, 2 o 3: ")
                
                if num == "3":
                    alarma = True
                    print("Activaste los sensores de movimiento")

            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura abierta con exito")

    elif opcion == "2":
        veces_seguidas_forzar = 0 
        energia -= 10
        tiempo -= 3
        
        print("Hackeando..")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Progreso: {paso * 25}%, Código: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("HACKEAR ABRIO UNA CERRADURA")
            codigo_parcial = ""

    elif opcion == "3":
        veces_seguidas_forzar = 0 
        tiempo -= 1
        recuperacion = 15
        
        if alarma:
            print("No es posible descansar con la alarma sonando..")
            energia -= 10  
        energia += recuperacion
        if energia > 100:
            energia = 100
        print(f"Descansaste. Tu energia actual: {energia}")

    else:
        print("Esta opcion no es valida.")
        tiempo -= 1

print("\nRESULTADO FINAL")
if cerraduras_abiertas == 3:
    print(f"VICTORIA. El {agente} abrio la boveda.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energia.")
elif tiempo <= 0:
    print("DERROTA: Se acabo el tiempo.")
else:
    print("DERROTA: La misión fallo.")


#Ejercicio 5#

vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo = 12

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() or nombre == "":
    print("Ocurrio un error. Solo se permiten letras")
    nombre = input("Nombre del Gladiador: ")

print("\n INICIO DEL COMBATE")

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elegi una accion:")
    print("1- Ataque Pesado")
    print("2- Ráfaga Veloz")
    print("3- Curar")

    opcion = input("Opcion: ")
    
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Error: Ingresa un numero valido (1, 2 o 3)")
        opcion = input("Opcion: ")

    if opcion == "1":
        daño_final = float(ataque_pesado_base)
        
        if vida_enemigo < 20:
            daño_final = ataque_pesado_base * 1.5
            print("GOLPE CRITICO")
        vida_enemigo -= daño_final
        print(f"Atacaste al enemigo por {daño_final} puntos de daño")

    elif opcion == "2":
        print("Inicia rafaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            if vida_jugador > 100:
                vida_jugador = 100
            print(f"Curado! Vida actual: {vida_jugador}")
        else:
            print("¡No quedan pociones! Pierdes el turno buscando una")

    if vida_enemigo > 0:
        vida_jugador -= ataque_enemigo
        print(f"El enemigo te ataco por {ataque_enemigo} puntos de daño!")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caido en combate.")