import random

first_parts = ["pratyush", "Luna", "Shadow", "Crystal", "Iron", "Storm", "Echo"]
second_parts = ["blade", "fang", "light", "song", "heart", "fire", "wind"]

def random_name():
    first = random.choice(first_parts)
    second = random.choice(second_parts)
    return first + second

for _ in range(10):
    print(random_name())
