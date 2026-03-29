#Ejercicio 1#

edad = int(input("Ingresa la edad: "))

if edad >= 18:
    print("Es mayor de edad")
else:
    print("Es menor de edad")


#Ejercicio 2#

nota = float(input("Ingresa la nota: "))

if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

#Ejercicio 3#

numero = int(input("Ingresa un numero: "))

if numero % 2 == 0:
    print("Ha ingresado un número par")
else:
    print("Por favor, ingrese un número par")

#Ejercicio 4#

edad = int(input("Ingresa tu edad: "))

if edad < 12:
    print("Pertenece a: Niño/a")
elif edad >= 12 and edad < 18:
    print("Pertenece a: Adolescente")
elif edad >= 18 and edad < 30:
    print("Pertenece a: Adulto/a joven")
else:
    print("Pertenece a: Adulto/a")


#Ejercicio 5#

password = input("Ingresa la nueva contraseña: ")

if 8 <= len(password) <= 14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")

#Ejercicio 6#

consumo = float(input("Ingrese su consumo mensual de energía eléctrica en kWh: "))

if consumo < 150:
    print("Consumo bajo")
elif 150 <= consumo <= 300:
    print("Consumo medio")
else:
    print("Consumo alto")
    if consumo > 500:
        print("Considere medidas de ahorro energético")

#Ejercicio 7#

frase = input("Ingresa una frase: ")

ultimo_caracter = frase[-1]

vocales = "aeiouáéíóúAEIOUÁÉÍÓÚ"

if ultimo_caracter in vocales:
    print(frase + "!")
else:
    print(frase)

#Ejercicio 8#

nombre = input("Ingresa el nombre: ")

print("Opciones: \n1. Mayusculas \n2. Minusculas \n3. Con primera letra mayuscula")
opcion = input("Elija una opcion (1, 2 o 3): ")

if opcion == "1":
    print(nombre.upper())
elif opcion == "2":
    print(nombre.lower())
elif opcion == "3":
    print(nombre.title())
else:
    print("La opcion seleccionada no es valida. Elija una opcion (1, 2 o 3): ")


#Ejercicio 9#

magnitud = float(input("Ingresa la magnitud del terremoto en la escala de Richter: "))

if magnitud < 3:
    print("Muy leve (imperceptible)")
elif magnitud < 4:
    print("Leve (ligeramente perceptible)")
elif magnitud < 5:
    print("Moderado (sentido por personas, pero generalmente no causa daños)")
elif magnitud < 6:
    print("Fuerte (puede causar daños en estructuras débiles)")
elif magnitud < 7:
    print("Muy Fuerte (puede causar daños significativos)")
else:
    print("Extremo (puede causar graves daños a gran escala)")


#Ejercicio 10#

hemisferio = input("En que hemisferio estas? Opciones: N o S ").upper()
mes = int(input("Que mes del año es? (1-12): "))
dia = int(input("Que dia es?: "))
estacion = ""

if (mes == 12 and dia >= 21) or (mes == 1) or (mes == 2) or (mes == 3 and dia <= 20):
    estacion_norte = "Invierno"
elif (mes == 3 and dia >= 21) or (mes == 4) or (mes == 5) or (mes == 6 and dia <= 20):
    estacion_norte = "Primavera"
elif (mes == 6 and dia >= 21) or (mes == 7) or (mes == 8) or (mes == 9 and dia <= 20):
    estacion_norte = "Verano"
else:
    estacion_norte = "Otoño"

if hemisferio == "N":
    estacion = estacion_norte
else:
    if estacion_norte == "Invierno": 
        estacion = "Verano"
    elif estacion_norte == "Primavera": 
        estacion = "Otoño"
    elif estacion_norte == "Verano": 
        estacion = "Invierno"
    elif estacion_norte == "Otoño": 
        estacion = "Primavera"

print(f"Estas en la estacion: {estacion}")