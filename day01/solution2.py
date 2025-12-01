import os

currentPath = os.path.normpath(os.path.realpath(os.path.split(__file__)[0]))

filename = os.path.join(currentPath, "input.txt")

with open(filename, "r") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

notches = 100
position = 50
zeroCount = 0

for inst in lines:

    direction = inst[0]
    distance = int(inst[1:])

    for i in range(distance):
        if direction == 'L':
            position -= 1
            if position == -1:
                position = 99
        elif direction == 'R':
            position += 1
            if position == 100:
                position = 0
        
        if position == 0:
            zeroCount += 1

    print(position)

print()
print(zeroCount)