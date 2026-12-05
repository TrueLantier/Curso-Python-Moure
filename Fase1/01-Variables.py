mi_variable = "mi cadena"
print(mi_variable)
print(mi_variable.upper())
print(mi_variable.lower())
print(mi_variable.title())

my_int = 1
my_bool = True
my_float = 3.14
my_set = {1, 2, 3}
my_dictionary = {"name": "angel"}

print(my_int, my_bool, my_float, my_set, my_dictionary)

my_int_to_str = str(my_int)
print(type(my_int_to_str))
print(type(print())) # Primero imprime vacío y luego el tipo
print(type(print(1))) # Tipo "NoneType"

print(len(mi_variable)) # 9 caracteres

print("Este es el valor de:", my_bool) # Hace espaciado solo
print("Este es el valor de:", my_dictionary)

name, surname, alias, edad = "Angel", "Pro", "Lantier", float(25)
print("Mi nombre:", name, ",estudio:",  surname,",mi alias:",  alias, ",mi edad", edad)

#Input

algo = input("Escribe algo: ") # Entrada por consola
age = input("Escribe tu edad: ")

print(algo, age)

# Cambiar tipo al descaro
algo = 25
age = "Angel"
print(age, algo)

# 'Forzar' el tipo
address: str = "Mi dirección"
address = 32
print(address, type(address))
address = True
address = 1.1
