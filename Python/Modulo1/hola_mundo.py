print('¡Hola, Mundo!')

#Esto es un comentario

"""esto es un comentario
de varias lineas
hola
hola"""

print("2:")

ella_dijo="Ella dijo \"¡Hola, Mundo!\""
print(ella_dijo)

cadena_de_varias_lineas="""Holaaa. me llamo Antonella.
Tengo 16 años y estoy estudiando Python."""

print(cadena_de_varias_lineas)

#Probar True or False en esta zona más adelante

print("2.1:")

a = b = c = 10

print(a)
print(b)
print(c)

print("División con decimales:")

division= 7 / 3
print(division)

print("División redondeada:")

division2= 7 // 3
print(division2)

print("Porcentaje")

porcentaje= 50 % 100

print(porcentaje)

print("2.2:")

print("Aritmética")

a= 10
b= 3

suma= a + b
resta= a - b
multiplicación= a * b
division_decimal= a / b
división_redondeada= a // b
módulo= a % b
potencia= a ** b

print(suma)
print(resta)
print(multiplicación)
print(division_decimal)
print(división_redondeada)
print(módulo)
print(potencia)

print("De comparación")

Igual=a == b
Diferente= a != b
Mayor= a > b
Menor = a < b 
Mayor_o_igual= a >= b
Menor_o_igual= a <= b
 
print(Igual)
print(Diferente)
print(Mayor)
print(Menor)
print(Mayor_o_igual)
print(Menor_o_igual)

print("Operadores lógicos")

#and= True si ambos son verdaderos
#or= True si al menos uno es verdadero
#not= Si es True, lo invierte a False. Si es False, lo invierte a True
resultado_and = (a > 5) and (b < 5)   # True
resultado_or = (a > 15) or (b < 5)   # True
resultado_not = not (a > 5)   # False

print(resultado_not)
print(resultado_or)
print(resultado_not)

print("3:")

print("Estructuras condicionales")

#if, elif y else

Calificación = 90

print("Calificación:")
print(Calificación)

if Calificación >= 90:
    print("Excelente")
elif Calificación >=80:
    print("Muy bien")
elif Calificación >= 60:
    print("Bien")
else:
    print("Desaprobado")
    

print("3:") 

print("For")

Frutas= ["Manzana", "Banana", "Pera", "Uva"]

for Fruta in Frutas:
    print(Fruta)
    
Operaciones=[a+b, a-b, a*b, a//b]
for Operación in Operaciones:
    print(Operación)


print("While")

Contador= 0

while Contador <= 5:
    print(Contador)
    Contador += 1
    
contador=[0, 1, 2, 3, 4, 5]

for número in contador:
    print(número)
    
print("""Control de bucles
Break""")

Contador= 0

while True:
    print(Contador)
    Contador += 1
    if Contador == 5:
        break
    
    
    
print("Continue")

for i in range(10):
    if i % 2 == 0:
        continue
    print(i)
    
    """% sirve, en este caso, para detectar números pares.
    Si i (cada número individualmente) es par, entonces se saltea esa parte del codigo y pasa al siguiente
    número (que va a ser impar) y ese es el que luego se va a mostrar"""
    
for i in range(5):
    pass #después se sigue

print("""4:
Estructura de datos
Listas""")

Frutas=["Manzana", "Banana", "Naranja"]

print("Inicio a fin")
print(Frutas[0])
print(Frutas[1])
print(Frutas[2])


print("Fin a inicio")
print(Frutas[-1])
print(Frutas[-2])
print(Frutas[-3])

print("Métodos de lista")
print("append")

Frutas=["Manzana", "Banana", "Naranja"]
Frutas.append("Pera")
print(Frutas)

for fruta in Frutas:
    print(fruta)
    
print("insert")

Frutas.insert(1, "Uva")

for fruta in Frutas:
    print(fruta)

print("remove")

Frutas.remove("Banana")

for fruta in Frutas:
    print(fruta)
    
print("pop")

Fruta_eliminada= Frutas.pop(2)
print(Frutas)
print(Fruta_eliminada)

for fruta in Frutas:
    print(fruta)
    
print("prueba")
Frutas.insert(1, Fruta_eliminada)

print(Frutas)