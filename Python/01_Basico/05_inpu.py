# La función input() en Python permite interactuar con el 
# usuario a través de la consola, obteniendo datos que pueden ser procesados posteriormente en el programa.

# Entrada básica
# Puedes solicitar al usuario que introduzca información con un mensaje personalizado:

nombre = input("Hola, ¿cómo te llamas?\n")
print(f"Hola {nombre}, encantado de conocerte")



# Conversión de tipos

# La función input() siempre devuelve una cadena de texto. 
# Si necesitas otro tipo de dato, como un entero, debes realizar una conversión explícita:

age = input("¿Cuántos años tienes?\n")
age = int(age)
print(f"Tienes {age} años")


# Entrada múltiple

# Con input() también puedes capturar múltiples valores en una sola línea utilizando el método split():

print("Obtener múltiples valores a la vez")
country, city = input("¿En qué país y ciudad vives?\n").split()
 
print(f"Vives en {country}, {city}")








