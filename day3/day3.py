#!/usr/bin/env python3

tree_map = []

with open('day3.input', 'r') as stream:
    for line in stream:
        tree_map.append(list(line.strip()))

enable_status = True

# part 1
squares = 0
for y, row in enumerate(tree_map):
    for x, item in enumerate(row):
        print('-'*20)
        if item == '.':
            print(f"No # at ({x}, {y})")
            continue
        print(f"# at ({x}, {y})")

        top_left = x
        top_right = top_left
        while top_right < len(row):
            print(f"\tBoring to ({top_right}, {y}) from ({x}, {y})")
            if row[top_right] == '#' and top_right != top_left:
                square_size = top_right - top_left
                print(f'\t\t# found at ({top_right}, {y}) of size {square_size}')
                try:
                    bottom_left = tree_map[y+square_size][top_left]
                    bottom_right = tree_map[y+square_size][top_right]
                    if bottom_left == '#' and bottom_right == '#':
                        print(f'\t\t\tSquare Found! TL: ({top_left}, {y}), TR: ({top_right}, {y}), BL: ({top_left}, {y+square_size}), BR: ({top_right}, {y+square_size})')
                        squares += 1
                    else:
                        print(f'\t\t\t No Square Found...')
                except IndexError:
                    pass
            top_right += 1
print(squares)
