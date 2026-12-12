my_condition = True

if my_condition and 1:
    print("True")

my_condition = False

if not my_condition or 1:
    print("False")

my_condition = 5 * 2
if my_condition:
    print(f"Se ejecuta {my_condition}")

my_condition = 0
if my_condition:
    print(f"Se ejecuta {my_condition}")
else:
    print(f"No se ejecuta {my_condition}")

if my_condition > 0:
    print(f"Se ejecuta {my_condition}")
elif my_condition == 0:
    print(f"Se ejecuta {my_condition}")
else:
    print(f"No se ejecuta {my_condition}")

my_string = "Hello"
if my_string:
    print(f"Se ejecuta {my_string}")

my_string = ""
if my_string:
    print(f"Se ejecuta {my_string}")
else:
    print(f"No se ejecuta {my_string}")