"""
En python TODO es un objeto. Es un lenguaje orientado a objetos.
"""
my_list = [1, 2, 3]
a, b, c = my_list
print(my_list) # formateo automático
print(type(my_list))

my_list_two = list()
my_other_list = []

print(len(my_list), len(my_other_list), len(my_list_two))

my_other_list = [35, 1.77, "Angel", True, 35, "Eduardo"]
print(type(my_other_list)) # Lista igual

print(my_list[0])
print(my_list[-1])
print(my_other_list.count(35)) # 2

print(my_list + my_other_list)  # Increíble, concatena y une las listas

my_other_list.append("Pedraza")
print(my_other_list)

my_other_list.insert(2, False)
print(my_other_list)

my_new_list = my_other_list.copy() # COPIA por valor

my_other_list.remove(35) # Elimina el primero
print(my_other_list)
print(my_other_list.pop())
print(my_other_list.pop(1))

my_other_list.reverse()
print(my_other_list)
my_other_list.clear()
print(my_other_list)

print(my_new_list)
my_list.reverse()
my_list.sort()
print(my_list)

my_other_list = [35, 1.77, "Angel", True, 35, "Eduardo"]
print(my_other_list[0:3])
