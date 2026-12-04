localPath = "day3.txt"
input = open(localPath, "r", encoding="utf8")
map_raw = input.read()

map_rows = map_raw.splitlines()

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