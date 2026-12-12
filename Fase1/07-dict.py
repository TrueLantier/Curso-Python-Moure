my_dict = dict()
print(type(my_dict))

my_dict = {
    "Nombre" : "Angel",
    "Apellido": "Pedraza",
    "Edad": 25,
    "Lenguajes": {"Python", "Swift", "Kotlin"},
    7: "Días de la semana"
    }

print(my_dict)
print(my_dict["Nombre"])
my_dict["Ocupación"] = "Programador"
my_dict["Nombre"] = "Eduardo"

del my_dict["Nombre"]
print(my_dict)

print("Eduardo" in my_dict) # No valores
print("Edad" in my_dict) # Sí claves

print(my_dict.items())
print(my_dict.keys())
print(my_dict.values())
print(my_dict.fromkeys(("Apellido", 1))) # Crear diccionario conclaves sin valores

my_new_dict = dict.fromkeys(my_dict)
print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict, ("Angel", 1))
print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict, ("Angel", 1)) # Pasar este valor a todas las claves
print(my_new_dict)

print(list(my_dict))
print(list(my_dict.values()))
print(type(my_dict.values()))