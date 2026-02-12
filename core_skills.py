import random

rand_list = random.sample(range(1, 20), k=10)

list_comprehension_below_10 = [ num for num in rand_list if num < 10]

def find_below_10(num: int) -> bool:
    return True if num < 10 else False

list_comprehension_below_10_filter = filter(find_below_10, rand_list)

assert list_comprehension_below_10 == list(list_comprehension_below_10_filter)