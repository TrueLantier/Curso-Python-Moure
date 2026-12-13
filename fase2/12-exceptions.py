numberOne, numberTwo, numberThree = 1, "2", 3

try:
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except:
    print("Se ha producido un error (1)")

try:
    numberTwo = 2
    print(numberOne + numberTwo)
    print("No se ha producido un error (2)")
except:
    print("Se ha producido un error")
else:
    print("Else")
finally:
    print("Siempre se ejecuta: (finally)")

try:
    numberTwo = "2"
    print(numberOne + numberTwo)
    print("No se ha producido un error")
except TypeError:
    print("Se ha producido un error (3)")


