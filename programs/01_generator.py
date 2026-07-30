def my_gen(total:int):
    for i in range(1, total + 1):
        yield i


list_A:int = [ x**2 for x in range(1,101)]

my_generator = my_gen(len(list_A))
print ("============= Generator =============")
for i in range(len(list_A)):
    gen:int = next(my_generator)
    if gen != 10:
        print(f"number {gen} is generated.")
        print(f"Value of list_A at index {gen-1} is {list_A[gen-1]}.")
    else:
        print(f"Generator reached {gen}, stopping iteration.")
        break



def run_data(stop_row:int):
    print ("============= Generator =============")
    for i in range(len(list_A)):
        gen:int = next(my_generator)
        if gen != stop_row:
            print(f"number {gen} is generated.")
            print(f"Value of list_A at index {gen-1} is {list_A[gen-1]}.")
        else:
            print(f"Generator reached {gen}, stopping iteration.")
            break

run_data(20)

# Exercise 2 — Generator:
# Write a generator function called count_up that yields numbers from 1 up to a given 
# limit — one at a time. Then use a for loop to print each value.

def count_up(limit:int):
    for i in range(1, limit + 1):
        yield i

# Example usage:
print("============= Count Up Generator =============")
for num in count_up(5):
    print(num)