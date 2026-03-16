#Decisión simple

""" edad_usuario = int(input("Ingresa tu edad: "))

if edad_usuario >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad") """

#Decisión múltiple con elif

""" nota_evaluacion = float(input("Ingresa una calificación (1 a 7): "))

if nota_evaluacion == 7:
    print("Excelente")
elif nota_evaluacion >= 6:
    print("Muy bien")
elif nota_evaluacion >= 5:
    print("Bien")
elif nota_evaluacion >= 4:
    print("Suficiente")
else:
    print("Insuficiente") """

#Condiciones anidadas

""" numero_entero = int(input("Ingresa un número entero: "))

if numero_entero != 0:
    if numero_entero > 0:
        print("Número positivo")
    else:
        print("Número negativo")
else:
    print("Es cero") """

#Condición de borde

valor_rango = int(input("Ingresa un número entre 1 y 100: "))

if valor_rango == 1 or valor_rango == 100:
    print("Estás en un límite permitido")
elif 1 < valor_rango < 100:
    print("Dentro del rango")
else:
    print("Fuera del rango")