#____________________________________________________
#________________ PART 1 ____________________________
#____________________________________________________

square_count = 0
with open ("day3.txt", "r") as file:
    lines = file.read().splitlines()
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == '#':
                k = 1
                while j + k < len(lines[i]):
                    if lines[i][j + k] == '#':
                       if i + k < len(lines) and lines[i + k][j] == '#' and lines[i + k][j + k] == '#':
                            square_count += 1
                    k += 1

print(square_count)

#____________________________________________________
#________________ PART 2 ____________________________
#____________________________________________________

pts = {(i, j) for i in range(len(lines)) for j in range(len(lines[0])) if lines[i][j] == '#'}

square_count = 0

for (x1, y1) in pts:
    for (x2, y2) in pts:
        if (x1, y1) == (x2, y2):
            continue

        dir_x = x2 - x1
        dir_y = y2 - y1

        corner1 = (x2 - dir_y, y2 + dir_x)
        corner2 = (x1 - dir_y, y1 + dir_x)

        if corner1 in pts and corner2 in pts:
            square_count += 1

print(square_count // 4)