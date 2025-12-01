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
    if inst[0] == 'L':
        position -= int(inst[1:])
        while position < 0:
            position += notches
    elif inst[0] == 'R':
        position += int(inst[1:])
        while position >= notches:
            position -= notches
    else:
        raise Exception('fuck')
    if position == 0: 
        zeroCount += 1
        print("!! ", end='')
    print(position)

print()
print(zeroCount)