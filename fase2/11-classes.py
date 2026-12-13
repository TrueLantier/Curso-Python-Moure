class Class:
    pass        # pass es un cuerpo vacío.

print(Class())
print(Class)

class MyPerson:
    def __init__(self) -> None:
        pass

class Person:
    def __init__(self, name, surname, alias = "Sin alias"):
        self.name = name
        self.surname = surname
        self.age = 25
        self.full_name = f"{name} {surname} {alias}" # Atributo completo
        self.__language = "English" # Modificador privado
        # self.full_name = self.name + " " + self.surname

    def walk(self):
        print(f"full_name: {self.full_name} está caminando")

    def speak(self):
        print(self.age)
        return self.__language

    


my_person = Person("Angel", "Eduardo")
print(my_person.name, my_person.surname, my_person.age)
print(my_person.full_name)
my_person.walk()

my_other_person = Person("Sunny", "Nephis", "Cassie")
print(my_other_person.full_name)
my_other_person.walk()
my_other_person.full_name = "Meditación Fitness Lectura"
print(my_other_person.full_name)
print(my_other_person.speak())