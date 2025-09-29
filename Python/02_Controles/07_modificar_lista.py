# En Python, puedes modificar listas de varias formas, así como añadir nuevos elementos de manera eficiente. A continuación te mostramos algunos ejemplos básicos para hacerlo.

# Modificar una lista
# Modificar un elemento específico

# Puedes acceder a un elemento de la lista por su índice y asignarle un nuevo valor para modificarlo.

# Ejemplo: Modificar un elemento en la lista
# Modificar un elemento
lista1 = [1, 2, 3, 4, 5]
lista1[0] = 20  # Cambia el primer elemento
print(lista1)  # [20, 2, 3, 4, 5]


# Añadir elementos a una lista
# Forma larga y menos eficiente

# Puedes añadir elementos a una lista utilizando el operador +, pero es menos eficiente ya que crea una nueva lista en memoria.

# Ejemplo: Añadir elementos de manera menos eficiente
# Forma larga y menos eficiente
lista1 = [1, 2, 3]
lista1 = lista1 + [4, 5, 6]  # Añade los elementos
print(lista1)  # [1, 2, 3, 4, 5, 6]

# Forma corta y más eficiente

# Una forma más eficiente de añadir elementos es utilizando 
# el operador +=, que modifica la lista original directamente.

# Forma corta y más eficiente
lista1 = [1, 2, 3]
lista1 += [7, 8, 9]  # Añade los elementos de manera más eficiente
print(lista1)  # [1, 2, 3, 7, 8, 9]
















