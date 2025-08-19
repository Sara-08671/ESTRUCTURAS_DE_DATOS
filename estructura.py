# listas creación
lista = [1,2,3,4,5,6,7,8,9,10]
print(lista)

# listas acceso
print(lista[6]) # Acceso al primer elemento

# lista vacia
lista_vacia = []

# Lista vacia voy a ingresar elementos
lista_vacia.oppend(1) # Agregar un elemnto a la lista vacia
print(lista_vacia) # Imprimir la lista despues de agregar

# Un elemento tipo texto
lista_vacia.oppend("Hola")# Agregar un elemento a la lista vacia
print(lista_vacia)

# Inserta un boleano en la enmedia de 0 y 1
lista_vacia.insert(1, True) # Insertar un elemento a la lista
print(lista_vacia)

#Mostrar ultimo elemento de la lista
print(f"ultimo elemento de la lista es {lista_vacia}")
#Imprimir el ultimo elemento de la lista
print(lista_vacia[- 1])

#mostrar longitud de la lista
print(f"cuantos elementos tienen la lista {len(lista_vacia)}")
#Imprimir la longitud de la lista
#Eliminar un elemento de la lista
lista_vacia.remove(1) #Eliminar un elemnto de la lista de la posicion indicada
# para que es pop( elimina el ultimo elemnto de la lista)
lista_vacia.pop()#Eliminar el ultimos elemento de la lista
print(lista_vacia) #Imprmir la lista despues de eliminar el ultimo elemento
# modificar en una posicion especifica
lista_vacia[0] = "Modificado" #Modificar un elemento en una posicion especifica
print("\033[36m lista modificada", lista_vacia) #Imprmir la :",lista_vacia"
# Imprimir la lista despues de modificar un elemento
# extender lista
lista_vacia.extend([1,2,3])#Extender lista con una nueva lista
print("\033[35m lista extendida:", lista_vacia, "\033[0m")
#Listas de listas
listas_de_listas = [[1,2,3],[4,5,6],[7,8,9]]
print("\033[35m lista de listas:", listas_de_listas, "\033[0m")
#Imprmir la lista de listas
#Acceso a un elemento de una lista de listas
print("\033[35m Elemento de la lista de listas:", listas_de_listas, [1][2], "\033[0m")
# Imprmir un elemento especifico de la lista de listas
#Llenar listas con valores aleatorios 
import random
Lista_aleatoria = [random.randint(1, 100) for _ in range(10)]
# LIsta con 10 minutos aleatorios entre 1 y 100
print("\033[35m lista aleatoria:", Lista_aleatoria, "\033[0m")
# Imprimir la lista aleatoria
#usando numpy para valoresnaleatorios en listas
import numpy as np
lista_numpy = np.random.randint(1, 100, size=10).tolist()# lista con 10 numeros aleatorios
print("\033[35m lista numpy aleatoria:", lista_numpy, "\033[0m")
#Imprmir la lista numpy aleatoria
#operaciones de las listas
lista_numpy.sort() #Ordenar la lista numpy
print("\033[35m lista numpy ordenada:", lista_numpy, "\033[0m")
#Imprmir la lista muy ordenada
#Invertir la lista
lista_numpy.reverse() #Invertir la lista numpy
print("\033[35m lista numpy invertida:", lista_numpy, "\033[0m")
#imprmir la lista numpy invertida
#buscar un elemnto en la lista
print("\033[35m Buscar elemento en la lista numpy:", 30 in lista_numpy, "\033[0m")
#Buscar elemento en la lista numpy
#buscar en la lista vacia
print("\033[35m Buscar elemento en la lista vacia:", 2 in lista_vacia, "\033[0m")
#Buscar elemento en la lista vacia
#buscar pero con index
print("\033[35m Buscar elemento en la lista numpy:", lista_vacia.index(3), "\033[0m")
# buscar elemnto en la lista vacia con index
#contar cuantas veces aparece un elemento en la lista
print ("\033[35m Contar elemnto en la lista numpy:", lista_numpy.count(50), "\033[0m")
# copiar una lista
lista_copiada = lista_numpy.copy() #Copiar la lista numpy
print("\033[35m Lista copiada:", lista_copiada, "\033[0m")

listaCopia = lista_numpy[:]
print("\033[35m Copia num:", listaCopia, "\033[0m")

lista_numpy.clear()
print("\033[35m Lista numpy limpia:", lista_numpy, "\033[0m")

lista_concatenada = lista_vacia + lista_copiada
print("\033[32m Lista concatenada:", lista_concatenada, "\033[0m")
print("\033[35m Mayor valor de la lista copiada:", max(lista_copiada), "\033[0m")

print("\033[35m Tamaño de la lista copiada:", len(lista_copiada), "\033[0m")
