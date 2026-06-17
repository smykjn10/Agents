my_list = [0, 1, 2, 1, 0, 0, 1, 0, 2, 3, 3, 4, 1, 4]
target = 2

index = 0
last_seen_index = -1  # Agar target na mile to -1 rahega

# Poori list ko scan karein
while index < len(my_list):
    if my_list[index] == target:
        last_seen_index = index  # Target milne par index update karein
    index += 1  # Pointer ko hamesha aage badhayein

print("Last occurrence index:", last_seen_index)