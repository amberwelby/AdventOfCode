localPath = "day3.txt"
input = open(localPath, "r", encoding="utf8")
map_raw = input.read()

map_rows = map_raw.splitlines()

# Part 1
squares = 0 
top_row = 0
left_col = 0
right_col = 1

for row in map_rows:
    while left_col < len(row) - 1:    
        if map_rows[top_row][left_col] == '#':
            # check if there's a # in the rest of the row
            while right_col < len(row):
                if map_rows[top_row][right_col] == '#':
                # if there is, check that distance down
                    bottom_row = top_row + (right_col - left_col)
                    if bottom_row < len(map_rows):
                        if map_rows[bottom_row][left_col] == '#' and map_rows[bottom_row][right_col]  == '#':
                            # print(f"top row: {top_row}, left col: {left_col}, right col: {right_col}, bottom row: {bottom_row}")
                            squares += 1
                right_col += 1
        left_col += 1
        right_col = left_col + 1
    top_row += 1
    left_col = 0
    right_col = 1

print(f"Squares: {squares}")

# Part 2
squares = 0 
top_row = 0
right_row = 0
left_col = 0
right_col = 1
seen = ""

for row in map_rows:
    while left_col < len(row) - 1:  
        # find the top corner  
        if map_rows[top_row][left_col] == '#':
            # print(f"{top_row}, {left_col}, {map_rows[top_row][left_col]}")
            # print(f"left: {top_row} {left_col}")
            # find the right corner
            while right_col < len(row): 
                for right_row in range(map_rows.index(row), len(map_rows)):
                    # print(f"{} {right_row} {right_col} - {second_row[right_col]}")
                    if map_rows[right_row][right_col] == '#':
                        # print(f"right: {right_row} {right_col}")
                        # now we have a line, so check the pivot of those
                        down_col = right_row - top_row
                        down_row = right_col - left_col
                        # print((right_row + down_row) < len(map_rows))
                        # print(down_row < len(row))
                        if (top_row + down_row) < len(row) and (left_col - down_col) < len(map_rows) and (right_row + down_row) < len(row) and (right_col - down_col) < len(map_rows):
                            # print(f"{map_rows[top_row][left_col]} {map_rows[right_row][right_col]} {map_rows[top_row + down_row][left_col - down_col]} {map_rows[right_row + down_row][right_col - down_col]}")
                            if top_row + down_row >= 0 and (left_col - down_col) >= 0 and (right_row + down_row) >= 0 and (right_col - down_col) >= 0:
                                # print(f"{top_row + down_row}, {left_col - down_col}, {map_rows[top_row + down_row][left_col - down_col]}")
                                # print(f"{right_row + down_row}, {right_col - down_col}, {map_rows[right_row + down_row][right_col - down_col]}")
                                if map_rows[top_row + down_row][left_col - down_col] == '#' and map_rows[right_row + down_row][right_col - down_col] == '#':
                                    if top_row <= right_row:
                                        # print(f"({top_row}, {left_col}), ({right_row}, {right_col}), ({top_row + down_row}, {left_col - down_col}), ({right_row + down_row}, {right_col - down_col})")
                                        squares += 1
                                
                        right_row += 1
                right_col += 1
        left_col += 1
        right_col = left_col + 1
    top_row += 1
    left_col = 0
    right_col = 1

print(f"Squares: {squares}")                          

# if we find a second part at 3 across and 1 down, we can look for a third at -1 across and 3 down
# top/1    = top_row, left_col
# right/2  = top + [(right_col - left_col)][-(bottom_row - top_row)] 
# left/3   = top [-(bottom_row - top_row)][(right_col - left_col)]
# bottom/4 = right + [(right_col - left_col)][-(bottom_row - top_row)]