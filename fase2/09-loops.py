my_condition = 0

while my_condition < 10:
    print(my_condition)
    my_condition +=2
else:                               # Solo funciona si el bucle NO se rompe antes
    print("Mi condición es mayor o igual a 10")

while my_condition < 20:
    my_condition += 1
    if my_condition == 15:
        break
    print(my_condition)

my_list = [1, 2, 3, 4, 5]
for item in my_list: # for-each
    print(item)

my_tuple = (11, 22, 33, 44, 55)
for item in my_tuple:
    if item % 2 == 0:
        continue
    print(item)

my_dict = {1: "Angel", 2: "Eduardo", 3: "Java", 4: "Python"}
for key, value in my_dict.items(): # por defecto imprime solo keys
    print(key, value)
else:
    print("Mi diccionario a finalizado")