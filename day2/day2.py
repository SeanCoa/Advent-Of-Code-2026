#!/usr/bin/env python3

def compute_distances(curr, seq) -> dict: 
    mapping = ['r', 'o', 'y', 'g', 'b', 'v']
    output = {}
    for dest in mapping:
        if dest not in seq:
            output[dest] = -1
            continue
        if curr == dest:
            output[dest] = 6
            continue
        curr_index, dest_index = mapping.index(curr), mapping.index(dest)
        if dest_index < curr_index:
            output[dest] = (6-curr_index)+dest_index
        else:
            output[dest] = dest_index-curr_index
    return output

def read_input(file_name):
    with open(file_name, 'r') as stream:
        for line in stream:
            return line.strip()

seq = read_input('day2.input')

# part 1
total_1 = 0
curr_point = 'r'
for next_point in seq:
    total_1 += compute_distances(curr_point, seq)[next_point]
    curr_point = next_point

# part 2
total_2 = 0
curr_point = 'r'
while seq:
    weights = compute_distances(curr_point, seq)
    max_element = list(sorted(weights.items(), key=lambda x: x[1], reverse=True))[0]
    seq = seq.replace(max_element[0], '', 1)
    curr_point = max_element[0]
    total_2 += max_element[1]

print(f"Part 1: {total_1}")
print(f"Part 2: {total_2}")
