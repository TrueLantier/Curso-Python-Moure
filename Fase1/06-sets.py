my_set = set()
my_set = {"Java", "Kotlin", "Python"}
print(type(my_set))

my_other_set = {} # Inicialmente diccionario
print(type(my_other_set))
my_other_set = {1, 2, 3}
print(type(my_other_set))

print(len(my_other_set))
print(my_other_set.add("Angel"))
print(my_other_set)

"""
Los sets no son ordenados. Usan el hash.
No aceptan repetidos. Son mutables
"""

a, b, c, d = my_other_set
print(1 in my_other_set)
print("Angel" in my_other_set)
print("Angel" not in my_other_set)

my_new_set = my_set.union(my_other_set)
print(my_new_set.union({"C", "Bash"}))
print(my_new_set.difference(my_set))
