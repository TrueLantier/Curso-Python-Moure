my_tuple = ("a", "b", "c")
print(my_tuple)

my_other_tuple = ()
my_new_tuple = tuple()

my_other_tuple = (1, 2, "Angel")
print(my_other_tuple)
print(type(my_other_tuple))
print(my_other_tuple[0], my_other_tuple[-1])
print(my_other_tuple.count(2))
print(my_other_tuple.index("Angel"))

## Las tuplas son inmutables ##

my_sum_tuple = my_tuple + my_other_tuple
print(my_sum_tuple)
print(my_sum_tuple[0:5:2])

my_tuple = list(my_tuple)
print(my_tuple)

del my_other_tuple # Borrado completo
