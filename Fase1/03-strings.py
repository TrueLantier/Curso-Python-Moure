my_string = 'Mi String'
my_other_string = 'Mi otro String'

my_new_line_string = "Este es un String \ncon salto de línea" # Se admite también los demás
print(my_new_line_string)
my_scape_string = "\\tAquí se ignora el tabulador por la doble barra"
print(my_scape_string)

# Formas útiles de imprimir
name, surname, age = "Angel", "Eduardo", 25
print("Mi nombre es %s %s y mi edad es %d" % (name, surname, age))
print("Mi nombre es {} {} y mi edad es {}".format(surname, name, age))
print(f"Mi nombre es {name} {surname} y mi edad es {age}")

# Desempaquetado de caracteres
language = "python"
a, b, c, d, e, f = language
print(a, b, c, d, e, f)

# División
language_slice = language[1:3]
print(language_slice)

language_slice = language[1:]
print(language_slice)

language_slice = language[-2]
print(language_slice)

# Reversa
reversed_language = language[::-1]
print(reversed_language)

# Cortar por saltos
saltos = "abcdefghijkl"
string_con_saltos = saltos[1::2]
print(string_con_saltos)

# Funciones
print(language.capitalize()) # Poner primera letra en mayúscula
print(language.count("t"))
print(language.isnumeric())
print("1".isnumeric())
print(language.upper().isupper())
