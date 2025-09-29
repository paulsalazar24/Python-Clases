# En Python, las listas son secuencias mutables que pueden almacenar elementos de diferentes tipos. 
# Son una herramienta fundamental para manejar colecciones de datos.

# Creación de listas
# Podemos crear listas con diferentes tipos de datos:

# Ejemplo: Creación de listas

# Creación de listas
lista1 = [1, 2, 3, 4, 5]  # Lista de enteros
lista2 = ["manzanas", "peras", "plátanos"]  # Lista de cadenas
lista3 = [1, "hola", 3.14, True]  # Lista de tipos mixtos
 
# Otras formas de listas
lista_vacia = []  # Lista vacía
lista_de_listas = [[1, 2], ["calcetin", 4]]  # Lista de listas
matrix = [[1, 2], [2, 3], [4, 5]]  # Lista que representa una matriz



# Acceso a elementos por índice
# Los índices permiten acceder a elementos específicos de una lista.

# Recuerda: Los índices comienzan desde 0.

# Ejemplo: Acceso a elementos
 
print(lista2[0]) # 'manzanas'
print(lista2[1]) # 'peras'
print(lista2[-1]) # 'plátanos'
print(lista2[-2]) # 'peras'
print(lista_de_listas[1][0]) # 'calcetin'



# En Python, el slicing o rebanado es una técnica que permite acceder a una porción (sublista) de una lista utilizando un índice de inicio, fin y un paso. Es muy útil para manipular listas de manera eficiente.

# Slicing de listas
# El slicing se realiza utilizando la sintaxis [inicio:fin:paso]. Aquí hay algunos ejemplos prácticos:

# Ejemplo: Slicing de listas

# Lista original
lista1 = [1, 2, 3, 4, 5]
 
# Slicing de la lista
print(lista1[1:4])  # Sublista desde el índice 1 hasta el índice 4 (sin incluir el índice 4): [2, 3, 4]
print(lista1[:3])   # Sublista desde el inicio hasta el índice 3 (sin incluirlo): [1, 2, 3]
print(lista1[3:])   # Sublista desde el índice 3 hasta el final: [4, 5]
print(lista1[:])    # Copia completa de la lista: [1, 2, 3, 4, 5]
 
# Soluciones
# 1 -> [2, 3, 4]
# 2 -> [1, 2, 3]
# 3 -> [4, 5]
# 4 -> [1, 2, 3, 4, 5]
 


# En Python, el slicing ofrece un poder increíble para manipular listas de formas creativas. Aquí te mostramos dos trucos avanzados utilizando el slicing que te sorprenderán.

# Índices pares
# Puedes acceder a los elementos en índices pares usando un paso de 2. Este es un truco para extraer solo los elementos de los índices 0, 2, 4, 6, etc.

# Ejemplo: Índices pares
# Lista original
lista1 = [1, 2, 3, 4, 5, 6, 7, 8]
 
# Índices pares
print(lista1[::2])  # [1, 3, 5, 7]



# Índices en orden inverso
# Utilizando un paso negativo ([::-1]), puedes obtener la lista en orden inverso, lo cual es útil para revertir el contenido de la lista.

# Ejemplo: Índices inversos
# Lista original
lista1 = [1, 2, 3, 4, 5, 6, 7, 8]
 
# Índices inversos
 
print(lista1[::-1]) # [8, 7, 6, 5, 4, 3, 2, 1]

