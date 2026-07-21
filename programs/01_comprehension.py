list:int = [1, 2, 3, 4, 5]
print("============= List of Int =============")
print(list)

#  with loop 

list_A: int = [ x for x in range(1,10)]
#                          range(10) mean start from 1 to 9
print("============= List A =============")
print(list_A)

list_B: int = [x**2 for x in range(1,10)]
#              x**2 mean power of 2 =? 2**2 = 4, 3**2 = 9 ... n**2 = n*n
print("============= List B =============")
print(list_B)

list_C: int = [x**3 for x in range(1,10) if x%2 == 0]
#              x**3 mean power of 3 =? 2**3 = 8, 4**3 = 64 ... n**3 = n*n*n
#              if x%2 == 0 mean only even number will be included in the list
print("============= List C =============")
print(list_C)

list_D: int = [-x**3 for x in range(1,10) if x%2 != 0]
print("============= List D =============")
print(list_D)

dict_A: dict = {i+1: i**2 for i in range(1,10) if i%2 == 0}
print("============= Dict A =============")
print(dict_A)

set_A = { x*x for x in range(1,10)}
print("============= Set A =============")
print(set_A)

#  task convert to Write a list comprehension that converts all of them to Fahrenheit.
# (Formula: F = C * 9/5 + 32)
temps = [0, 20, 37, 100]

temps_F = [ ((temp * 9/5)+ 32) for temp in temps]
print("============= Temps in Fahrenheit =============")
print(temps_F)