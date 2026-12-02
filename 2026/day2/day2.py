## https://adventofcode.com/2026/day/2

localPath = "day2.txt"
input = open(localPath, "r", encoding="utf8")
program = input.read()

pattern = ['r', 'o', 'y', 'g', 'b', 'v']

distance = 0
ptr = 0
next = 0
last = 'r'

for char in program:
    if char == last:
        distance += 6
    else:
        next = pattern.index(char)  
        distance += (next - ptr) % 6
        ptr = next
    last = char

print(distance)

##### Part 2 #####
distance = 0
ptr = 0
next = 0

occs = [0, 0, 0, 0, 0, 0]

for char in program:
    occs[pattern.index(char)] += 1

checked = 6
while checked > 0:
    next = (next - 1) % 6
    if occs[next] > 0:
        distance += (occs[next] * 6) - 6 + ((next - ptr) % 6)
    ptr = next
    checked -= 1

print(distance)