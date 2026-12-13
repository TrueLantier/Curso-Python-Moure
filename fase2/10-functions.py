def my_function():
    print("My function")

my_function()

def sum_numbers(num1, num2):
    return num1 + num2

print(sum_numbers(1, 2))
print(sum_numbers("1", "2"))

def rest_numbers(num1: int, num2: int):
    return num1 - num2
print(rest_numbers(10, 5))

def print_name(name, surname):
    print(f"{name} {surname}")

print_name(surname="Dynas", name= "Hamel")

def print_name_with_default(name, surname, alias = "Sin alias"): # Valor por defecto
    print(f"{name} {surname} {alias}")

print_name_with_default("Hamel", "Dynas", "Muerte")
print_name_with_default("Hamel", "Dynas")

def print_texts(*text):
    print(type(text))
    for text in text:
        print(text)
print_texts("Hola", "Python")