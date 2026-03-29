#Ejercicio 1#

print("Hola Mundo!")

#Ejercicio 2#

nombre = input("Ingresa tu nombre ")
print("Hola ",nombre)

#Ejercicio 3

nombre = input("Ingresa tu nombre ")
apellido = input("Ingresa tu apellido ")
edad = int(input("Ingresa tu edad: "))
residencia = input("Ingresa tu lugar de residencia ")
print("Soy ", nombre ,apellido, " tengo ",edad ," años y vivo en ",residencia)


#Ejercicio 4#

radio = float(input("Ingresa el radio del circulo: "))
pi = 3.14159
perimetro = 2 * pi * radio
area = pi * (radio ** 2)
print("El perímetro es: ",perimetro)
print("El área es: ",area)

#Ejercicio 5#
segundos = float(input("Ingresa la cantidad de segundos: "))
horas = segundos/3600
print("Los segundos: ", segundos, " equivalen a ",horas, " horas.")


#Ejercicio 6#

num = int(input("Ingresa el numero del cual queres ver la tabla de multiplicar"))
print(num ,"x 1 =" ,num * 1)
print(num ," x 10 =" ,num * 2)
print(num ," x 2 =" ,num * 3)
print(num ," x3 =" ,num * 4)
print(num ," x 4 =" ,num * 5)
print(num ," x 5 =" ,num * 6)
print(num ," x 6 =" ,num * 7)
print(num ," x 7 =" ,num * 8)
print(num ," x 8 =" ,num * 9)
print(num ," x 9 =" ,num * 10)


#Ejercicio 7#

print("Ingresa los numeros que quieres calcular con las distintas operaciones (Estos numeros deben ser distinto de 0)")
nro1 = int(input("Ingresa el primer numero: "))
nro2 = int(input("Ingresa el segundo numero: "))

suma = nro1 + nro2
resta = nro1 - nro2
multiplicacion = nro1 * nro2
division = nro1 / nro2
print("Suma:" ,suma)
print("Resta:",resta)
print("Multiplicacion:",multiplicacion)
print("Division:",division)


#Ejercicio 8#

peso = float(input("Ingresa tu peso: "))
altura = float(input("Ingresa tu altura: "))

imc = peso / (altura ** 2)
print(f"El indice de masa Corporal es: {imc:.2f}")

#Ejercicio 9#

celsius = float(input("Ingresa la temperatura en grados celsius: "))
fahrenheit = (9 / 5) * celsius + 32
print(f"Los {celsius} grados celsius equivalen a {fahrenheit} grados Fahrenheit")


#Ejercicio 10#

n1 = float(input("Ingresa el numero 1: "))
n2 = float(input("Ingresa el numero 2: "))
n3 = float(input("Ingresa el numero 3: "))

promedio = (n1 + n2 + n3) / 3

print(f"El promedio de {n1}, {n2} y {n3} es: {promedio:.2f}")