#!/usr/bin/env python3

ids = {}

with open('day1.input', 'r') as stream:
    for line in stream:
        try:
            ids[line.strip()] += 1
        except KeyError:
            ids[line.strip()] = 1

sorted_ids = dict(sorted(ids.items(), key=lambda id: id[1], reverse=True))

product_1 = 1
for key in list(sorted_ids.keys())[:3]:
    product_1 *= int(key)

product_2 = 1
for key in list(sorted_ids.keys())[-3:]:
    product_2 *= int(key)

print(f"Most Common: {product_1}")
print(f"Least Common: {product_2}")
